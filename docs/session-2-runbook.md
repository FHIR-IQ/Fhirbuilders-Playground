# Session 2 Runbook — Build an MCP server over patient data

This is the live-build script. Each stage has a **prompt to paste into Claude Code** and a
**"done when"** check. Go one stage at a time — watch Claude Code work, read what it writes,
ask it questions. The point isn't to finish fastest; it's to *see how the pieces fit*.

**The goal:** an MCP server with two tools — `get_patient` (read a FHIR record) and
`search_clinical_notes` (semantic search over a patient's notes) — running against synthetic
patients.

> Reminder: **synthetic data only.** Everything here uses Synthea-generated patients. No real PHI.

---

## Stage 0 — Orient (2 min, no code)

> Read `README.md` and `CLAUDE.md` in this repo, then explain back to me in plain language:
> what are we building today, what does each tool do, and what is MCP actually giving the AI agent?

**Done when:** you can say, in one sentence, what an MCP server is and why a vector DB is in the picture.

---

## Stage 1 — Synthetic patients with Synthea

**Fast path (no Java needed) — recommended for the live session.** Synthea is a Java tool, and not
every machine has a Java runtime. You don't need it: MITRE publishes **pre-generated** Synthea FHIR
bundles. Use the **November 2021 R4** set — it includes narrative clinical notes (the September 2019
set does *not*, which breaks the search stages).

> Download a few pre-generated Synthea **R4 (Nov 2021)** FHIR bundles into `data/synthea/` for me —
> source: `synthetichealth/synthea-sample-data` → `downloads/synthea_sample_data_fhir_r4_nov2021.zip`.
> I only want a handful of patients, not the whole 90MB set. Then run
> `python3 scripts/inspect_synthea.py` and walk me through what's in one patient: their resources
> and a sample of the clinical-note text we'll search later.

**Optional — generate fresh (needs Java):** if you have a Java runtime and want to make your own
patients, ask Claude Code to clone Synthea and run it with note generation enabled. Slower, not
needed for today.

**Done when:** `data/synthea/` has a few FHIR bundles and `inspect_synthea.py` shows each patient's
resource tally **and** a clinical-note sample. (✅ Dry-run verified: 4 patients → 30 note documents.)

*Why it matters:* FHIR is the lingua franca of health data. Synthea gives us realistic-shaped
records without touching real patients. The narrative notes we'll search live in two spots —
`DocumentReference.content` and `DiagnosticReport.presentedForm` — both already decoded by the
inspector script.

---

## Stage 2 — Stand up pgvector on Supabase

The **Supabase MCP server is already wired into this repo** (`.mcp.json`, project
`hspqvcoinujtfodreqaf`). One-time auth in a real terminal (not the IDE extension):
run `claude` then `/mcp`, pick `supabase`, and authenticate. After that Claude Code can run
SQL against your project directly.

> Using the Supabase MCP server, enable the `pgvector` extension and create a `note_chunks` table:
> id, patient_id (text), note_text (text), and an `embedding vector(1536)` column. Save the SQL to
> `scripts/schema.sql` too so it's reproducible. Then confirm the extension and table exist.

If you'd rather use the Supabase CLI instead of the MCP server:

```bash
supabase login
supabase init
supabase link --project-ref hspqvcoinujtfodreqaf
```

**Done when:** the project has a `note_chunks` table with a `vector` column, and `.env` has your
`SUPABASE_*` values plus a `DATABASE_URL` (with the DB password) for the embedding script.

*Why it matters:* `pgvector` lets a plain Postgres table do similarity search — no separate
vector database to run.

---

## Stage 3 — FastMCP server + the first tool (`get_patient`)

> Create a FastMCP server at `mcp-server/server.py` with one tool, `get_patient`, that takes a
> patient id and returns their core info from our Synthea data (name, birthdate, conditions).
> Keep it simple and well-commented. Then show me how to run it with `fastmcp dev` and call the tool.

**Done when:** `uv run fastmcp dev mcp-server/server.py` runs and `get_patient` returns a patient.

*Why it matters:* This is the smallest possible working MCP server. Everything else is one more tool.

---

## Stage 4 — Embed the clinical notes

> Write `scripts/embed_notes.py` that pulls the clinical-note text out of our Synthea bundles,
> splits each note into chunks, creates an embedding for each chunk, and inserts them into the
> `note_chunks` table in Supabase. Run it and confirm rows landed with their vectors.

**Done when:** `note_chunks` has rows, each with text + an embedding.

*Why it matters:* "Embedding" = turning text into a vector that captures meaning, so *similar
ideas land near each other* even when the words differ.

---

## Stage 5 — The semantic search tool (`search_clinical_notes`)

> Add a second tool to the MCP server: `search_clinical_notes(patient_id, query)`. It should embed
> the query, do a pgvector similarity search against that patient's note chunks, and return the
> top few passages. Then let's test it: search one patient for something like "chest pain" and
> see if it surfaces the right notes even if those exact words aren't used.

**Done when:** a natural-language query returns relevant note passages for a patient.

*Why it matters:* This is the payoff — the agent can now *reason over* a patient's notes, not
just fetch them.

---

## Stage 6 — Hand the server to Claude Code

> Help me register this MCP server with Claude Code so the agent itself can call `get_patient`
> and `search_clinical_notes`. Then ask the agent a question that makes it use both tools, e.g.
> "Summarize this patient and tell me if there's anything about chest pain in their notes."

**Done when:** Claude Code calls your tools and answers using live patient data. **This is the showcase moment.**

---

## Stage 7 — Stretch / discussion: when a knowledge graph wins

> We did semantic search with a vector store. Explain — with a concrete clinical example — when a
> **knowledge graph** (like Graphiti) would do better: questions about *relationships over time*,
> e.g. "which medication was started after which diagnosis, and did the lab values change after?"
> What would it take to add Graphiti alongside what we built?

**Done when:** you can name one question a vector store answers well and one a knowledge graph answers better.

---

## If you fall behind

Each stage stands alone. Skip ahead and ask Claude Code to scaffold the earlier stage quickly,
or pair up with someone who got further. The runbook isn't a race — it's a map.
