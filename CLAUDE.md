# CLAUDE.md — working notes for Claude Code

This is a **teaching playground** for the FHIRBuilders cohort. Builders are often new to FHIR,
MCP, and sometimes to coding. Favor clear, small, runnable steps over clever or dense solutions.
Explain what you're doing as you go.

## What we're building (Session 2)

An **MCP server** (Python, FastMCP) that exposes two tools to an AI agent:

1. `get_patient` — reads a patient record from a FHIR server (Medplum)
2. `search_clinical_notes` — semantic search over clinical notes using Supabase + pgvector

Data comes from **Synthea** (synthetic patients). See `docs/session-2-runbook.md` for the
stage-by-stage build.

## Hard rules

- **Synthetic data only.** Use Synthea-generated patients. Never load, commit, or paste real
  PHI into this repo. If a builder pastes something that looks like real patient data, stop and flag it.
- **Secrets live in `.env`, never in code or git.** `.env` is gitignored; `.env.example` holds
  placeholders only.

## Tools wired up

- **Supabase MCP server** (`.mcp.json`, project `hspqvcoinujtfodreqaf`) — use it to run SQL, create
  tables, and inspect the database directly. Needs one-time auth: `claude` -> `/mcp` -> authenticate.

## Conventions

- **Language/tooling:** Python with `uv` (FastMCP is Python-first). Keep dependencies in `pyproject.toml`.
- **Run the server:** `uv run fastmcp dev mcp-server/server.py` (built during the session).
- **Keep it small:** one tool per concept, short functions, comments a beginner can follow.

## Where things go

- `mcp-server/` — the FastMCP server (created live)
- `scripts/` — data helpers like `load_synthea.py`, `embed_notes.py` (created live)
- `data/` — Synthea FHIR bundles (gitignored)
- `docs/session-2-runbook.md` — the live-build script
