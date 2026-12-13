<div align="center">

# Enterprise Observability, Monitoring & SRE Engineering

[![Prometheus](https://img.shields.io/badge/Prometheus-Metrics_%26_SLO-E6522C?style=for-the-badge&logo=prometheus&logoColor=white)](https://prometheus.io/)
[![Grafana](https://img.shields.io/badge/Grafana-SRE_Dashboards-F46800?style=for-the-badge&logo=grafana&logoColor=white)](https://grafana.com/)
[![OpenTelemetry](https://img.shields.io/badge/OpenTelemetry-Distributed_Tracing-425CC7?style=for-the-badge&logo=opentelemetry&logoColor=white)](https://opentelemetry.io/)
[![Elastic](https://img.shields.io/badge/ELK_Stack-Centralized_Logs-005571?style=for-the-badge&logo=elasticstack&logoColor=white)](https://www.elastic.co/)
[![Azure Monitor](https://img.shields.io/badge/Azure-Monitor_%26_App_Insights-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)](https://azure.microsoft.com/en-us/products/monitor)

**Full-stack Observability and Site Reliability Engineering (SRE) platform integrating Prometheus, Alertmanager, Grafana, ELK Stack (Fluent Bit + Logstash + Elasticsearch + Kibana), OpenTelemetry Collector, Azure Application Insights, Synthetic Blackbox Monitoring, and SLI/SLO Error Budget automation.**

</div>

---

## Architecture Overview

```mermaid
graph LR
    Apps["AKS Workloads & Linux/Windows VMs"] -->|"Metrics /metrics"| Prom["Prometheus + Node & Blackbox Exporters"]
    Apps -->|"Logs /var/log"| FB["Fluent Bit DaemonSet"]
    Apps -->|"OTLP gRPC 4317"| OTel["OpenTelemetry Collector"]
    FB -->|"Parsed JSON + trace_id"| LS["Logstash Pipeline"]
    LS -->|"ILM Index"| ES["Elasticsearch & Kibana"]
    OTel -->|"Traces & Metrics"| AppInsights["Azure Monitor & App Insights"]
    OTel -->|"Distributed Traces"| Tempo["Tempo / Jaeger"]
    Prom -->|"PromQL"| Grafana["Grafana SRE Dashboards"]
    Prom -->|"Burn-Rate & Infra Rules"| AM["Alertmanager"]
    AM -->|"Webhooks & SMTP"| Notify["Microsoft Teams & On-Call Email"]
```

---

## Key Capabilities

- **Metrics & Exporters:** Prometheus Kubernetes SD, Node Exporter (Linux/Windows infrastructure), Blackbox Exporter (synthetic HTTP 2xx availability), and custom application exporters.
- **Centralized Logging (ELK):** Fluent Bit DaemonSet with CRI/JSON parsers, Logstash pipeline enriching `correlation_trace_id`, and Elasticsearch ILM indices visualized in Kibana.
- **Distributed Tracing & APM:** OpenTelemetry Collector (`k8sattributes`, `batch`, `memory_limiter`) exporting to Tempo/Jaeger and Azure Application Insights.
- **Alerting & Escalation:** Multi-burn-rate SLO alerts and infrastructure critical alerts routed via Alertmanager with inhibition rules to Microsoft Teams and Email.
- **SLI / SLO & Error Budgets:** Declarative SLO definitions (`slo-error-budget.yaml`) and automated Python Error Budget release-gate calculator (`error_budget_calculator.py`).

---

## Repository Structure

```text
enterprise-observability-sre-platform/
├── .gitignore
├── README.md
├── prometheus/
│   ├── prometheus.yml                     # Scrape targets: K8s pods, Node & Blackbox exporters
│   └── alert-rules.yml                    # Infra alerts & multi-burn-rate SLO rules
├── alertmanager/
│   └── alertmanager.yml                   # Severity routing, inhibition, MS Teams & Email
├── grafana/
│   └── dashboards/
│       └── aks-node-app-health.json       # Importable CPU, Memory, P95 latency & SLO dashboard
├── logging/
│   ├── fluent-bit-daemonset.yaml          # Cluster-wide log shipper DaemonSet & parsers
│   └── logstash-pipeline.conf             # Logstash trace_id correlation & ILM output
├── opentelemetry/
│   └── otel-collector-config.yaml         # OTLP traces/metrics pipeline to Tempo & App Insights
├── azure-monitor/
│   ├── app-insights-terraform.tf          # Log Analytics, App Insights & SRE Action Group
│   └── terraform.tfvars.example
├── sre/
│   ├── slo-error-budget.yaml              # Availability & P95 latency SLO specification
│   └── error_budget_calculator.py         # Automated Error Budget & release-gate script
└── runbooks/
    └── sre-incident-rca-runbook.md        # Metric-Log-Trace correlation & blameless RCA guide
```

---

## Quick Start

```bash
# 1. Deploy Azure Log Analytics & Application Insights
cd azure-monitor
cp terraform.tfvars.example terraform.tfvars
terraform init && terraform apply

# 2. Deploy Fluent Bit & OpenTelemetry Collector to AKS
kubectl apply -f ../logging/fluent-bit-daemonset.yaml

# 3. Validate SLO Error Budget & Release Gate
python3 ../sre/error_budget_calculator.py
```

---

## Author

**Kishan Maurya** — Senior DevSecOps & Azure Platform Engineer  
[LinkedIn](https://www.linkedin.com/in/kishan-devops) • [Email](mailto:Kishan.maurya4312@gmail.com)
