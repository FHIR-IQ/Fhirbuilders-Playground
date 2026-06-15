# FHIRBuilders Playground

A hands-on sandbox for the **Claude Code for Healthcare AI** cohort. New builders clone this,
open Claude Code, and build a real thing in one sitting — no prior FHIR or MCP experience needed.

## The use case we're showing off

By the end of Session 2 you'll have an **MCP server that gives an AI agent live access to patient data**:

- Pull a patient's record from a **FHIR** server (`get_patient`)
- **Semantically search their clinical notes** — ask "any history of chest pain?" and get the
  relevant note passages back, not just keyword matches (`search_clinical_notes`)

Then we talk about *when a knowledge graph beats a vector store* for clinical reasoning.

All of it runs on **synthetic patients** — no real PHI ever touches this repo.

## Session 2 — Mon Jun 15, 1:00–2:30 PM ET · "MCP servers + vector DB"

**Stack:** FastMCP · Medplum (FHIR) · Synthea · Supabase + pgvector · Graphiti (stretch)

| Link | What |
|------|------|
| https://fhirbuilders.com/cohort/cohort-00/session-2 | Session overview + workflow |
| https://fhirbuilders.com/cohort/cohort-00/session-2/learn | Study guide (skim blocks 1–3 first) |
| https://meet.google.com/cjr-azsx-udq | Join the call |

## Quickstart

```bash
git clone <this-repo>
cd "Fhirbuilders Playground"
cp .env.example .env        # fill in as you go — the runbook tells you when

# then open Claude Code and follow the runbook:
#   docs/session-2-runbook.md
```

You don't pre-build anything. **The build *is* the session** — `docs/session-2-runbook.md`
is a sequence of prompts you hand to Claude Code, one stage at a time, and watch it work.

> Didn't finish the Vercel frontend from Session 1? Doesn't matter — today's MCP work
> doesn't need a deployed frontend. Bring what you have.
