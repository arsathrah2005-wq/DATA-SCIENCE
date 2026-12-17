import random
import re
import sqlite3
from datetime import datetime, timedelta
from typing import Optional, Tuple

import pandas as pd
import streamlit as st
from sklearn.ensemble import IsolationForest

DB_PATH = "aiops_logs_v2.db"

LOG_PATTERN = re.compile(
    r"^(?P<timestamp>\S+)\s+\[(?P<service>[^\]]+)\]\s+"
    r"(?P<method>GET|POST|PUT|DELETE)\s+(?P<endpoint>\S+)\s+"
    r"status=(?P<status>\d{3})\s+latency=(?P<latency>[\d.]+)ms"
    r"(?:\s+err=(?P<error>.*))?$"
)


def init_db(db_path: str = DB_PATH) -> None:
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("PRAGMA journal_mode=WAL;")
    cursor.execute("PRAGMA synchronous=NORMAL;")
    cursor.execute("PRAGMA busy_timeout=5000;")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS server_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT NOT NULL,
        service_name TEXT NOT NULL,
        endpoint TEXT NOT NULL,
        status_code INTEGER NOT NULL,
        response_time_ms REAL NOT NULL,
        error_msg TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS anomaly_alerts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        window_start TEXT NOT NULL,
        service_name TEXT NOT NULL,
        top_endpoint TEXT NOT NULL,
        error_count INTEGER NOT NULL,
        avg_latency_ms REAL NOT NULL,
        anomaly_score REAL NOT NULL,
        root_cause_hint TEXT NOT NULL,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP,
        UNIQUE(window_start, service_name)
    )
    """)

    cursor.execute("CREATE INDEX IF NOT EXISTS idx_logs_ts_service ON server_logs(timestamp, service_name);")
    conn.commit()
    conn.close()


def parse_raw_log_line(line: str) -> Optional[Tuple[str, str, str, int, float, Optional[str]]]:
    match = LOG_PATTERN.match(line.strip())
    if not match:
        return None
    data = match.groupdict()
    return (
        data["timestamp"],
        data["service"],
        data["endpoint"],
        int(data["status"]),
        float(data["latency"]),
        data["error"] if data["error"] else None,
    )


def simulate_and_ingest_logs(rows: int = 900, inject_incident: bool = True) -> int:
    services = ["auth-service", "payment-api", "order-worker", "inventory-svc"]
    endpoints = {
        "auth-service": ["/api/v1/login", "/api/v1/token"],
        "payment-api": ["/api/v1/charge", "/api/v1/refund"],
        "order-worker": ["/api/v1/orders", "/api/v1/dispatch"],
        "inventory-svc": ["/api/v1/stock", "/api/v1/reserve"],
    }

    base_time = datetime.now() - timedelta(minutes=45)
    raw_lines = []

    for i in range(rows):
        ts = (base_time + timedelta(seconds=i * 3)).isoformat(timespec="seconds")
        svc = random.choice(services)
        ep = random.choice(endpoints[svc])

        is_spike = inject_incident and (i > rows - 120) and (svc == "payment-api")
        if is_spike:
            status = random.choice([500, 502, 504, 200])
            latency = round(random.uniform(950.0, 2800.0), 2)
            err = "UPSTREAM_GATEWAY_TIMEOUT" if status >= 500 else ""
        else:
            status = 200 if random.random() > 0.025 else 500
            latency = round(random.uniform(35.0, 210.0), 2)
            err = "INTERNAL_DB_LOCK" if status >= 500 else ""

        err_part = f" err={err}" if err else ""
        raw_lines.append(f"{ts} [{svc}] POST {ep} status={status} latency={latency}ms{err_part}")

    parsed_records = [rec for line in raw_lines if (rec := parse_raw_log_line(line)) is not None]

    conn = sqlite3.connect(DB_PATH)
    conn.executemany("""
        INSERT INTO server_logs (timestamp, service_name, endpoint, status_code, response_time_ms, error_msg)
        VALUES (?, ?, ?, ?, ?, ?)
    """, parsed_records)
    conn.commit()
    conn.close()
    return len(parsed_records)


def run_anomaly_detection() -> int:
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM server_logs", conn)
    conn.close()

    if df.empty:
        return 0

    df["window_start"] = pd.to_datetime(df["timestamp"]).dt.floor("1min")
    df["is_error"] = (df["status_code"] >= 500).astype(int)

    agg = df.groupby(["window_start", "service_name"]).agg(
        total_requests=("id", "count"),
        error_count=("is_error", "sum"),
        avg_latency_ms=("response_time_ms", "mean"),
        top_endpoint=("endpoint", lambda x: x.mode().iloc[0]),
        top_error=("error_msg", lambda x: x.dropna().mode().iloc[0] if not x.dropna().empty else "HIGH_LATENCY_ONLY")
    ).reset_index()

    agg["error_rate"] = agg["error_count"] / agg["total_requests"].clip(lower=1)

    feature_cols = ["total_requests", "error_count", "avg_latency_ms", "error_rate"]
    model = IsolationForest(contamination=0.08, random_state=42)
    agg["pred"] = model.fit_predict(agg[feature_cols])
    agg["anomaly_score"] = model.decision_function(agg[feature_cols])

    anomalies = agg[agg["pred"] == -1]

    conn = sqlite3.connect(DB_PATH)
    inserted = 0
    for _, row in anomalies.iterrows():
        hint = (
            f"Endpoint {row['top_endpoint']} triggered {row['top_error']} "
            f"({int(row['error_count'])} errors, {row['avg_latency_ms']:.1f}ms avg latency)"
        )
        cur = conn.execute("""
            INSERT OR IGNORE INTO anomaly_alerts
            (window_start, service_name, top_endpoint, error_count, avg_latency_ms, anomaly_score, root_cause_hint)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            str(row["window_start"]),
            row["service_name"],
            row["top_endpoint"],
            int(row["error_count"]),
            round(float(row["avg_latency_ms"]), 2),
            round(float(row["anomaly_score"]), 4),
            hint,
        ))
        inserted += cur.rowcount
    conn.commit()
    conn.close()
    return inserted


def main() -> None:
    st.set_page_config(page_title="AIOps Log Anomaly Engine", layout="wide")
    init_db()

    st.title("AIOps: Real-Time Server Log Anomaly & Root-Cause Engine")

    with st.sidebar:
        st.header("Pipeline Controls")
        inject = st.checkbox("Simulate Payment-API Incident", value=True)
        if st.button("Ingest New Logs & Run ML", type="primary"):
            ingested = simulate_and_ingest_logs(rows=600, inject_incident=inject)
            new_alerts = run_anomaly_detection()
            st.success(f"Ingested {ingested} logs | Flagged {new_alerts} new anomalies")

        if st.button("Reset Database"):
            conn = sqlite3.connect(DB_PATH)
            conn.execute("DELETE FROM server_logs")
            conn.execute("DELETE FROM anomaly_alerts")
            conn.commit()
            conn.close()
            st.warning("Database cleared.")

    conn = sqlite3.connect(DB_PATH)
    logs_df = pd.read_sql_query("SELECT * FROM server_logs", conn)
    alerts_df = pd.read_sql_query("SELECT * FROM anomaly_alerts ORDER BY window_start DESC", conn)
    conn.close()

    if logs_df.empty:
        st.info("No logs in SQLite yet. Click 'Ingest New Logs & Run ML' in the sidebar to start.")
        st.stop()

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Logs Parsed", f"{len(logs_df):,}")
    col2.metric("5xx Server Errors", f"{int((logs_df['status_code'] >= 500).sum()):,}")
    col3.metric("Avg Response Latency", f"{logs_df['response_time_ms'].mean():.1f} ms")
    col4.metric("ML Anomaly Windows", len(alerts_df))

    st.divider()

    services = ["All"] + sorted(logs_df["service_name"].unique().tolist())
    selected_svc = st.selectbox("Filter by Microservice", services)

    filtered_logs = logs_df if selected_svc == "All" else logs_df[logs_df["service_name"] == selected_svc].copy()
    filtered_logs["minute"] = pd.to_datetime(filtered_logs["timestamp"]).dt.floor("1min")

    trend = filtered_logs.groupby(["minute", "service_name"])["response_time_ms"].mean().unstack()
    st.subheader("Response Latency Trend (ms per Minute)")
    st.line_chart(trend)

    st.subheader("Detected Anomaly Alerts & Root-Cause Hints")
    if alerts_df.empty:
        st.success("No anomalies detected in current traffic.")
    else:
        st.dataframe(
            alerts_df[[
                "window_start", "service_name", "top_endpoint",
                "error_count", "avg_latency_ms", "anomaly_score", "root_cause_hint"
            ]],
            use_container_width=True,
            hide_index=True,
        )


if __name__ == "__main__":
    main()