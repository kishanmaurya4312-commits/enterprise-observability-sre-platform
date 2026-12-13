# SRE Incident Investigation & Root Cause Analysis (RCA) Runbook

## 1. Metric -> Log -> Trace Correlation Workflow
1. **Alert Trigger (Metrics):** Alertmanager fires `HighErrorBudgetBurnRate` to Microsoft Teams & Email.
2. **Trace Inspection (OpenTelemetry / App Insights):** Filter Tempo / Application Insights by `http.status_code >= 500` over the incident window and copy the failing `trace_id`.
3. **Log Correlation (ELK / Kibana):** Query Kibana index `enterprise-app-logs-*` with `correlation_trace_id:"<trace_id>"` to inspect exact stack traces and upstream dependency timeouts.

## 2. Synthetic Availability Probe Failure (`SyntheticEndpointDown`)
- Verify Blackbox Exporter probe output:
  ```bash
  curl -s "http://blackbox-exporter.monitoring.svc.cluster.local:9115/probe?target=https://api.enterprise-prod.example.com/actuator/health&module=http_2xx"
  ```
- Inspect AGIC/NGINX Ingress controller pods and backend endpoint readiness (`kubectl get endpoints -n payments-prod`).

## 3. Blameless Post-Incident RCA Template
| Field | Details |
|---|---|
| **Incident ID** | INC-YYYY-XXXX |
| **Severity / Impact** | SEV-1 / Error Budget consumed: X% |
| **Detection Time -> MTTR** | T0 (Alert fired) -> T1 (Mitigated) -> T2 (Resolved) |
| **Root Cause** | Technical & systemic cause (e.g., connection pool exhaustion) |
| **Corrective Actions** | Action items with owner, Jira ticket, and due date |
