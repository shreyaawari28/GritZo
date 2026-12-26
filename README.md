<div align="center">

<img src="https://img.shields.io/badge/GZ-GRITZO-0D9488?style=for-the-badge&labelColor=10252B" alt="GRITZO" height="36" />

# GRITZO

**Intelligent banking support. Responsible routing.**

An offline-first, multilingual intent classification and uncertainty-aware routing system for financial customer support.

[![Python](https://img.shields.io/badge/Python-10252B?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![PyTorch](https://img.shields.io/badge/PyTorch-10252B?style=flat-square&logo=pytorch&logoColor=white)](https://pytorch.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-10252B?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-10252B?style=flat-square&logo=react&logoColor=white)](https://react.dev)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-10252B?style=flat-square&logo=postgresql&logoColor=white)](https://postgresql.org)
<br/>
[![Docker](https://img.shields.io/badge/Docker-10252B?style=flat-square&logo=docker&logoColor=white)](https://docker.com)
[![Kubernetes](https://img.shields.io/badge/Kubernetes-10252B?style=flat-square&logo=kubernetes&logoColor=white)](https://kubernetes.io)
[![Nginx](https://img.shields.io/badge/NGINX-10252B?style=flat-square&logo=nginx&logoColor=white)](https://nginx.org)
[![Cloudflare](https://img.shields.io/badge/Cloudflare-10252B?style=flat-square&logo=cloudflare&logoColor=white)](https://cloudflare.com)

[Overview](#overview) &nbsp;·&nbsp; [Architecture](#architecture) &nbsp;·&nbsp; [Performance](#performance) &nbsp;·&nbsp; [Deployment](#deployment) &nbsp;·&nbsp; [Quickstart](#quickstart)

<sub>NavUtkarsh 2026 Grand Finale · PS-02 · Team 4Prawns / NU-21</sub>

</div>

---

## Overview

Financial support messages often look similar despite describing different problems. GRITZO understands the request, identifies the appropriate support destination and recognizes when human intervention is necessary.

<table>
<tr>
<td width="50%" valign="top">
<h3>01 &nbsp; Intent intelligence</h3>
Fine-tuned DistilBERT across 77 banking intents, strengthened through counterfactual learning and outlier exposure.
</td>
<td width="50%" valign="top">
<h3>02 &nbsp; Responsible routing</h3>
Calibrated confidence, risk-aware thresholds and contextual checks for ambiguous or out-of-scope messages.
</td>
</tr>
<tr>
<td valign="top">
<h3>03 &nbsp; Multilingual support</h3>
English, Hindi and Marathi text and voice input, powered by an offline IndicTrans2 translation bridge.
</td>
<td valign="top">
<h3>04 &nbsp; Customer & operator experience</h3>
Customer chat, live triage, human review, batch processing and model intelligence in a unified application.
</td>
</tr>
<tr>
<td valign="top">
<h3>05 &nbsp; Scalable infrastructure</h3>
Docker-packaged inference, Nginx gateway, Kubernetes orchestration and verified automatic pod scaling.
</td>
<td valign="top">
<h3>06 &nbsp; Privacy-first persistence</h3>
Shared PostgreSQL storage for routing records, with raw customer text storage disabled by default.
</td>
</tr>
</table>

## Architecture

```mermaid
flowchart TD
    A[Customer chat / Admin console] --> B{Input language}
    B -->|Hindi or Marathi| C[IndicTrans2]
    B -->|English| D[DistilBERT]
    C --> D
    D --> E[Temperature calibration]
    E --> F[Risk-aware routing and contextual checks]
    F --> G[Routing decision]
    G --> H[Application response]
    G --> I[(PostgreSQL)]
    I --> J[Human review and analytics]
    classDef accent fill:#0D9488,stroke:#0F766E,color:#fff
    class C,D,G accent
```

English bypasses translation. Hindi and Marathi are translated before classification. Both models run inside the same backend container. Browser speech recognition and synthesis may require network access; model inference itself can run offline after provisioning.

| Decision | Meaning |
| :--- | :--- |
| `auto_handle` | Select the appropriate support destination |
| `clarify_with_top_k` | Request additional context |
| `human_escalate` | Refer to a human reviewer |
| `suspected_oos_review` | Withhold automatic routing for suspected out-of-scope input |

The direct-routing customer chat revision is under local development: it will display actual inference results without a simulated ticket progress tracker. Routing is not equivalent to resolving a banking issue.

## Performance

<table>
<tr>
<td align="center"><strong>91.55%</strong><br/><sub>Validation Accuracy</sub></td>
<td align="center"><strong>91.56%</strong><br/><sub>Validation Macro-F1</sub></td>
<td align="center"><strong>0.9987</strong><br/><sub>OOS AUROC</sub></td>
</tr>
<tr>
<th align="left">Validation metric</th>
<th align="center">Baseline</th>
<th align="center">Optimized</th>
</tr>
<tr>
<td>Accuracy</td>
<td align="center">82.36%</td>
<td align="center"><strong>91.55%</strong></td>
</tr>
<tr>
<td>Macro-F1</td>
<td align="center">79.32%</td>
<td align="center"><strong>91.56%</strong></td>
</tr>
</table>

Validation uses 2,001 examples. OOS AUROC is from a separate robustness evaluation; OOS FPR95 was 0.85%. These metrics do not measure multilingual end-to-end accuracy.

<details>
<summary><b>Historical test benchmark & model configuration</b></summary>
<br/>

The original project README reports the following separate CUDA parity benchmark on 3,080 test examples under `POLICY-BALANCED-980` with high-risk override. The underlying artifact has not been independently checked for this revision.

| Metric | OE-CF-001 | EXP-005 |
| :--- | ---: | ---: |
| Accuracy | 92.76% | 92.08% |
| Macro-F1 | 92.77% | 92.09% |
| Top-3 recall | 97.69% | 97.24% |
| Calibrated ECE | 0.0148 | 0.0208 |
| Auto-routed team accuracy | 99.33% | 99.51% |

- Classifier: `OE-CF-001` · DistilBERT base uncased
- Translation: `ai4bharat/indictrans2-indic-en-dist-200M`
- Calibration: `CAL-OE-CF-001` · T = 1.364035
- Deployed routing policy: `POLICY-OE001-RISK-AWARE-V2`
- Contextual safeguard: `CONTEXTUAL-SUFFICIENCY-V2-B`

</details>

## Deployment

<table>
<tr>
<td align="center"><strong>29%</strong><br/><sub>Initial image reduction</sub></td>
<td align="center"><strong>1 → 3 → 1</strong><br/><sub>Verified autoscaling</sub></td>
<td align="center"><strong>569 MiB</strong><br/><sub>Dual-model memory</sub></td>
</tr>
</table>

```mermaid
flowchart TD
    U[External users] --> C[Cloudflare Tunnel]
    C --> N[Nginx gateway + React]
    subgraph K[Kubernetes · single node]
      N --> S[Backend Service]
      S --> P[Inference pods · 1 to 3]
      P --> D[(PostgreSQL)]
      D --> V[Persistent volume]
      M[Metrics Server] --> H[HPA]
      H -. scales .-> P
    end
    classDef accent fill:#0D9488,stroke:#0F766E,color:#fff
    class P,H accent
```

| Layer | Implementation |
| :--- | :--- |
| Gateway | Nginx · Basic Auth · reverse proxy · rate limiting |
| Orchestration | Docker Desktop / kind · Kubernetes Services |
| Autoscaling | HPA · 1–3 replicas · 60% CPU target |
| Storage | PostgreSQL StatefulSet · 2 GiB PVC |
| Connectivity | Cloudflare outbound HTTPS tunnel |

<details>
<summary><b>Verified infrastructure measurements</b></summary>
<br/>

| Measurement | Result |
| :--- | ---: |
| Original → optimized backend image | 3.28 GB → 2.33 GB |
| Multilingual backend image | 3.67 GB |
| Nginx frontend image | 74.5 MB |
| Dual-model steady-state memory | 569.1 MiB |
| Hindi cold request | 3.01 s |
| Marathi warm request | 1.71 s |
| Concurrent multilingual request latency | 5.84–6.05 s |

The original backend demonstrated automatic scale-up and scale-down under k6 traffic. The multilingual version passed isolated container verification and Kubernetes rolling deployment; sustained multilingual autoscaling remains unverified. The earlier customer queue is process-local and requires a single replica or shared storage. The direct-routing revision is not yet deployment-verified. The single-node cluster does not provide multi-node high availability.

</details>

## Quickstart

**Prerequisites:** Python 3.11, Node.js, PostgreSQL and separately provisioned model artifacts.

<details open>
<summary><b>01 &nbsp; Backend setup</b></summary>
<br/>

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
if (!(Test-Path .env)) { Copy-Item .env.example .env }
pip install torch==2.11.0 --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt
pip install -r requirements-backend.txt
pip install sentencepiece==0.2.3
```

Configure `DATABASE_URL` and `TEST_DATABASE_URL`, restore the trained checkpoint and complete IndicTrans2 cache, and set `INTENTFIT_MULTILINGUAL_BRIDGE_ENABLED=true`. Use the compatible locked CUDA runtime instead if needed. Check the project's dependency manifests for additional translation requirements.

```powershell
python scripts/verify_env.py
alembic upgrade head
.\.venv\Scripts\uvicorn.exe backend.main:app --host 127.0.0.1 --port 8000
```

</details>

<details open>
<summary><b>02 &nbsp; Frontend setup</b></summary>
<br/>

In a separate terminal:

```powershell
cd frontend
npm ci
npm run dev
```

| Interface | Local URL |
| :--- | :--- |
| Admin console | [localhost:5173](http://localhost:5173/) |
| Customer portal | [localhost:5173/customer](http://localhost:5173/customer) |
| Backend readiness | [localhost:8000/api/v1/ready](http://localhost:8000/api/v1/ready) |

</details>

<details>
<summary><b>03 &nbsp; Testing and deployment</b></summary>
<br/>

```powershell
# Backend
.\.venv\Scripts\pytest.exe -q

# Frontend
cd frontend
npm run typecheck
npm test -- --run
npm run build
```

On the prepared deployment machine, after building and verifying the intended version, run the following from `IntentFit_Deploy_Workspace/kubernetes_deployment/`:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\prepare_images.ps1
powershell -ExecutionPolicy Bypass -File scripts\update_deployment.ps1
powershell -ExecutionPolicy Bypass -File scripts\verify_deployment.ps1
powershell -ExecutionPolicy Bypass -File scripts\get_public_url.ps1
```

Keep rollback images and persistent storage intact. Quick Tunnel URLs are temporary. Deployment tooling may not be present in a source-only clone.

</details>

## Project structure

```text
GRITZO/
├── backend/       API, inference, privacy and migrations
├── frontend/      React + TypeScript interface
├── configs/       Calibration and routing policies
├── docs/          Architecture and research reports
├── notebooks/     Dataset exploration
├── scripts/       Training and inference utilities
├── tests/         Automated verification
└── README.md
```

Model checkpoints, private environment variables, caches and dataset splits are intentionally excluded from Git. Deployment tooling is maintained in the integrated deployment workspace.

[Architecture notes](docs/ARCHITECTURE_AND_PROCESS.md) · [Project documentation](docs/PROJECT_DOCUMENTATION.md) · [Handoff guide](docs/HANDOFF.md)

---

<div align="center">

**GRITZO** · Built for NavUtkarsh 2026

<sub>Team 4Prawns · NU-21 · PS-02</sub>

<sub>Better routing begins with knowing when not to guess.</sub>

</div>
