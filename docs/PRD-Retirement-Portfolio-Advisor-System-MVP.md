# Product Requirement Document
**Retirement Portfolio Advisor System (MVP)**
**Version**: 0.1
**Date**: 2026-12-07
**Target Workflow**: AWS AI-DLC MVP profile (`/aidlc mvp`)
**Deployment Target**: MicroK8s cluster

## 1. Intent Summary

Build a first working increment of a multi-agent retirement portfolio system that:

- Runs specialized AI Trading Strategy Agents (Python) on a defined asset-class universe using virtual money and historical data
- Rates the surviving strategies by performance and robustness
- Maps the winners to asset-class sleeves (stocks, bonds, TIPS, REITs, etc.)
- Applies basic retirement constraints
- Produces a final target allocation
- Requires human approval before any handoff
- Runs on a MicroK8s cluster

This is an **MVP**: one complete, auditable allocation cycle. No live trading, no production portfolio tracking, no advanced UI.

## 2. Problem & Goals

**Problem**
Individual investors lack a transparent, repeatable way to let specialized strategy agents compete on historical data, then turn the winners into a constrained retirement allocation under human oversight.

**Goals (MVP)**
- Demonstrate the full loop: tournament → rating → mapping → constraints → allocation → human approval
- Keep the Python engine and TypeScript orchestration loosely coupled
- Deploy both components on MicroK8s
- Produce an auditable JSON allocation that a human can approve or reject

## 3. Users

| User | Need |
|------|------|
| Portfolio owner | Trigger an allocation run, review the result, approve or reject |
| System operator | Deploy and observe the services on MicroK8s |

## 4. Scope

### In Scope (MVP)
- Asset-class universe defined as liquid ETF/index symbols (configurable)
- Call to AI Trading Strategy Agents (via HTTP/MCP) that returns a ranked leaderboard
- Mapping of strategies to asset-class sleeves
- Application of simple retirement constraints (max drawdown ceiling, TIPS floor, cash buffer)
- Final weight synthesis
- Human approval gate
- Audit log of the run
- Kubernetes manifests for MicroK8s (both services)

### Out of Scope (MVP)
- Live or paper trading / broker integration
- Automatic rebalancing
- Full UI (CLI or simple API + JSON is sufficient)
- Advanced multi-user support
- Continuous learning / automatic strategy evolution beyond what the Python engine already does
- Production-grade observability, auth, or multi-tenancy

## 5. Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-1 | System SHALL accept a run request containing a symbol list, date range, and constraints | Must |
| FR-2 | System SHALL call the AI Trading Strategy Agents engine and receive a ranked list of surviving strategies with metrics | Must |
| FR-3 | System SHALL map surviving strategies to asset-class sleeves and produce raw scores | Must |
| FR-4 | System SHALL apply retirement constraints and produce normalized final weights | Must |
| FR-5 | System SHALL pause for human approval before emitting the final allocation | Must |
| FR-6 | System SHALL persist an audit record (inputs, leaderboard summary, mapping, constraints applied, final weights, approval decision) | Must |
| FR-7 | System SHALL expose a simple trigger (HTTP endpoint or CLI) to start a run | Must |
| FR-8 | Both services SHALL be deployable on MicroK8s via Kubernetes manifests or Helm | Must |

## 6. Non-Functional Requirements

| ID | Requirement | Target |
|----|-------------|--------|
| NFR-1 | End-to-end run (excluding long backtests) should complete in under 15 minutes for a small universe | Soft |
| NFR-2 | All inter-service communication over HTTP or MCP inside the cluster | Must |
| NFR-3 | No secrets hardcoded; use Kubernetes secrets or environment variables | Must |
| NFR-4 | Services must restart cleanly on MicroK8s | Must |
| NFR-5 | Human approval must be explicit (no silent auto-approve) | Must |

## 7. Architecture (MVP)

Orchestrator (Mastra / TypeScript) calls Strategy Agents (Python) via HTTP/MCP and receives a ranked leaderboard JSON.

Stages: Intake → Simulation → Mapping → Constraints → Review → Handoff.

## 8. Key Stages (Orchestrator)

1. Intake – load universe + constraints
2. Simulation – call Python engine
3. Mapping – strategies → asset classes
4. Constraints – apply retirement rules + normalize
5. Review – human approval (suspend/resume)
6. Handoff – emit approved allocation JSON + audit log

## 9. Deployment (MicroK8s)

- Two Deployments + Services
- Strategy Agents service (Python)
- Orchestrator service (TypeScript)
- ConfigMap or Secret for symbols, date ranges, and constraints
- Optional: simple Ingress or port-forward for triggering runs

## 10. Success Criteria (MVP Done)

- [ ] A run can be triggered on the MicroK8s cluster
- [ ] The Python engine returns a leaderboard
- [ ] The orchestrator produces constrained final weights
- [ ] The run pauses and waits for explicit human approval
- [ ] An approved allocation JSON and audit record are written
- [ ] Both pods restart successfully and the flow still works

## 11. Open Questions / Assumptions

- Market data source for the Python engine (Yahoo Finance, local CSV, or other free source) — assumption: free historical data is sufficient for MVP
- Exact constraint values will be configurable
- Human approval mechanism for MVP can be a simple API endpoint or CLI flag
- AI Trading Strategy Agents repo will be wrapped with a thin FastAPI (or MCP) layer

## 12. How to Start with AI-DLC

1. Create a new project directory (or use this repo)
2. Install and configure AI-DLC
3. Run: `/aidlc mvp` with this PRD as the intent
4. Point the agent at this document and the starter files in `strategy-agents/` and `k8s/`
