<div align="center">

<img src="assets/linkedin/07-opsforge-operating-model.svg" width="720" alt="opsforge bespoke project visual — OPSFORGE LinkedIn showcase">

**INDEPENDENT ENGINEERING PORTFOLIO · OPSFORGE**

[GitHub Profile](https://github.com/sghatge) · [Portfolio](https://sghatge.github.io/adobe-campaign-v8-governance/)

</div>

---

# OPSFORGE

**AI does the checking. Humans make the call.**

OPSFORGE is a local platform for marketing and CRM operations teams. Controlled AI agents run campaign QA, audience validation and release-readiness checks. Anything production-impacting pauses for a named human approver, and every step lands in an audit trail.

[**▶ Watch the 2-minute walkthrough**](https://sghatge.github.io/opsforge/) · [Download v0.4.0](https://github.com/sghatge/opsforge/releases/latest) · [Changelog](CHANGELOG.md)

![OPSFORGE overview](docs/media/overview.png)

---

## Why it exists

Most "AI for operations" demos let the agent act and ask questions later. In campaign operations that is how a broken email reaches a million inboxes. OPSFORGE starts from the opposite assumption:

| Principle | How it's enforced |
| --- | --- |
| **Agents are defined, not improvised** | Every agent has a fixed plan and explicit tools. Nothing outside the plan runs. |
| **Humans gate sensitive outcomes** | QA sign-off and release recommendations pause until a named person approves. Agents cannot approve themselves. |
| **Failures can't be waved through** | Approving a failed QA or NOT READY result is an *override*: it needs a written reason and is logged as its own audit event. |
| **Everything is traceable** | Each run, step, output, approval and override is persisted in a run ledger and audit trail. |

## The governed approval flow

When a Campaign QA run fails, the approval screen says so plainly, and **Approve** stays locked until a reason is written:

![Override required on a failed QA result](docs/media/override.png)

The override is then recorded with the approver, verdict and reason, and highlighted in the audit trail:

![Audit trail with override highlighted](docs/media/audit.png)

## What's inside

| Capability | Description |
| --- | --- |
| Agent workspace | Seven registered agents, including an OPSFORGE Research Agent with bounded source retrieval and cited synthesis |
| Human approval workflow | Approval-gated steps pause runs until a named person decides |
| Override control (v0.4) | Failed results need a written reason (min 15 chars); logged as `approval.override` |
| Campaign QA engine | Rule-driven checks; rules are data, editable at runtime without code changes |
| Audience validation | CSV structure, duplicates, contact format and explicit-consent checks |
| Deployment readiness | Nine-point release gate; readiness opinion only, humans deploy |
| Process register | Five-dimension maturity scoring and SOP draft generation |
| ROI calculator | Net value including implementation, maintenance and review costs |
| Evidence register & audit | Every output and decision is persisted and traceable |
| Integration adapters | Mock CRM and an Adobe Campaign interface stub, both dry-run only |

<p align="center"><img src="docs/media/agents.png" width="49%" alt="Agent workspace"> <img src="docs/media/overview-dark.png" width="49%" alt="Dark theme"></p>

## Run it

Requirements: **Python 3.10+**. No third-party packages are required. For a local Gemini session, run `./run-gemini.ps1`; it requests the API key in a hidden prompt, starts the Gemini server on port 8766, and clears the key when the server stops.

```bash
git clone https://github.com/sghatge/opsforge.git
cd opsforge
python -m opsforge --demo
```

Then open <http://127.0.0.1:8765>. `--demo` seeds a realistic, fully synthetic sample environment, including one release decision waiting for your approval in the **Run Ledger**.

Options: `python -m opsforge --port 8901 --db /path/to/opsforge.db [--demo]`

**Try it in 60 seconds**
1. Open **Run Ledger** → click **Review** on the waiting run → enter your name → **Approve**.
2. Go to **Agent Workspace** → **Run sample task** on *Campaign QA Agent*. The sample campaign fails QA.
3. Open the run: **Approve** is locked until you write an override reason. Approve it, or reject it.
4. Check **Audit Trail**: the override is highlighted with your name and reason.

## Tests

```bash
python -m unittest discover -s tests -t .
```

72 automated tests cover the services, agent layer, override control, demo seeder and live HTTP integration.

## Honest limitations

- This is a **local MVP**, not a production deployment.
- The default provider is deterministic. The optional Gemini provider uses the Google Gen AI Interactions API through Python's standard library when `OPSFORGE_LLM_PROVIDER=gemini` and a server-side `GEMINI_API_KEY` is configured. Set `GEMINI_MODEL` to override the default (`gemini-3.6-flash`). The Research Agent ranks only source text supplied in its run; NotebookLM is not queried automatically. See [Research Agent v0.1](docs/RESEARCH_AGENT_V0_1.md) and [Gemini API setup](https://ai.google.dev/gemini-api/docs/get-started).
- **Adobe Campaign connectivity is not implemented.** The adapter is a dry-run interface stub; no credentials are read or stored.
- No authentication, multi-user access or role-based access yet.
- A minimum-length reason stops empty overrides, not meaningless ones. Two-person approval for overrides is on the roadmap.
- All demo data is synthetic. Do not connect this to a live production environment without the security work in the roadmap.

## Roadmap

| Release | Capability |
| --- | --- |
| v0.3 | Agent layer, configurable QA rules, approvals, adapters, run ledger, demo mode |
| **v0.4 (current)** | Failed-result override control, redesigned dashboard, walkthrough video |
| v0.5 | Authentication, role-based access, two-person approval for overrides, approval delegation |
| v1.0 | Enterprise-ready operational intelligence platform |

## Repository structure

```
opsforge/
├── README.md · ARCHITECTURE.md · IMPLEMENTATION_SPEC.md · CHANGELOG.md · LICENSE
├── pyproject.toml
├── opsforge/
│   ├── __init__.py · __main__.py · server.py · db.py
│   ├── services/            # processes, sop, qa, roi, segmentation,
│   │                        # readiness, adapters, agents, research, demo
│   └── static/index.html    # dashboard
├── docs/
│   ├── index.html           # project page (GitHub Pages)
│   ├── media/               # screenshots and walkthrough video
│   ├── AGENT_FRAMEWORK.md
│   └── PROCESS_SOP_TEMPLATE.md
└── tests/
```


### Signal-to-Execution workspace

The Streamlit showcase now includes a **Signal → Execution** workspace in `signal_pipeline.py`:

- Reads public RSS feeds using Python's standard library (no extra package or API key).
- Scores relevant items with transparent keyword weights and routes them to specialist analyst roles.
- Classifies signals as **Autonomous**, **Notify** or **Approve**.
- Records reviewer decisions and rationale in a downloadable CSV.
- Keeps all external actions disabled. Approval is a recorded decision, not permission to execute a CRM, SFTP, email or deployment action.

The public showcase keeps its decision ledger in Streamlit session state; it is not durable storage across restarts or users. Use the secured local OPSFORGE runtime for durable operational records. Feed availability and relevance depend on the public publishers.



### Governed runtime integration

The `signal_triage_agent` is registered in the existing OPSFORGE agent catalog and uses the same SQLite run ledger, evidence register, approvals table and audit events as the other agents. Its flow is:

1. Validate the signal and classify it deterministically.
2. File the assessment as evidence.
3. Complete low-risk triage automatically; pause **Approve** signals at the existing named-human approval gate.

The Signal → Execution Streamlit page can submit to a local runtime when `OPSFORGE_RUNTIME_URL=http://127.0.0.1:8765` is configured. The connector deliberately accepts loopback HTTP targets only. The public Streamlit Cloud showcase does not connect to a private local machine; leave this variable unset in the cloud deployment. Start the local OPSFORGE server and local Streamlit app on the same machine to use the connector.

A recorded approval is a risk decision only. No CRM, SFTP, email, deployment or other external action is executed.


## Author

Built by **Sangram Ghatge**, Marketing Ops & CRM technology lead (Adobe Campaign Classic v8, Salesforce, AI operations).
[LinkedIn](https://www.linkedin.com/in/sangram-g-2369705b) · [GitHub](https://github.com/sghatge)

## License

Copyright © 2026 Sangram Ghatge. All rights reserved. The code is published for viewing and evaluation; see [LICENSE](LICENSE).


## Streamlit showcase

A public Streamlit showcase is available in `streamlit_app.py`. It uses synthetic data only and documents the OPSFORGE operating model, proposed agent organisation, governance controls and 30-day roadmap. It does not connect to Paperclip or execute agents.

Deployment instructions: [docs/STREAMLIT_DEPLOYMENT.md](docs/STREAMLIT_DEPLOYMENT.md). Deploy from Streamlit Community Cloud using branch `main` and entrypoint `streamlit_app.py`.


## Repository governance

- [Security policy](SECURITY.md)
- [Contribution guide](CONTRIBUTING.md)
- [Repository governance baseline](docs/REPOSITORY_GOVERNANCE.md)
- [Governance CI check](.github/workflows/repository-governance.yml)

The governance workflow checks the presence of core project documents and rejects a tracked real `.env` file. The existing unit-test workflows remain separate and continue to run the project test suites.


## GenAI Engineering Lab

A six-week build-first learning environment covering LLM foundations, evidence-backed RAG, governed agents, evaluation, AI security and production engineering.

- [GenAI Engineering Lab application and setup](genai_engineering_lab/README.md)
- [Six-week engineering plan and acceptance criteria](docs/GENAI_ENGINEERING_LAB_PLAN.md)
- Streamlit entrypoint: `genai_engineering_lab/app.py` (deploy this path from Streamlit Community Cloud, branch `genai-engineering-lab`).

The initial release uses a transparent lexical retrieval baseline and simulated tools. It does not execute external actions and must not be used with confidential or production data.
