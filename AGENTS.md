# AGENTS.md

Project rules for writing long-form fiction with Gemini / Antigravity and OKF v0.2. Read before starting work.

## 0. Output Language Rule

- **All user responses, manuscripts (`novel/`), OKF document bodies (`okf/`), and `.ai/` notes MUST be written in Japanese** unless `<author>` explicitly requests another language.
- Keep OKF YAML frontmatter keys and conventional type names (e.g., `Character`, `World`, `Story State`) in English per OKF v0.2.

## 1. Author Profile & Directory Index

- Author (Owner): `<author>` (OKF Actor ID: `human:<author-id>`). Replace these placeholders during initial setup following `SETUP.md`.
- Roles: `<author>` is the owner/director; the AI acts as co-author, developmental editor, and continuity auditor.

### Directory Map

| Path | Scope | Role |
| --- | --- | --- |
| `novel/` | Manuscript (human-reviewed) | Master outline (`plot/outline.md`), beat sheets (`plot/beats/`), episodes (`episodes/`) |
| `okf/` | Story Bible bundle (OKF v0.2) | Canon settings, dynamic state (`state/current.md`), episode summaries, style guide |
| `sample/` | Reference works (**Read-Only**) | Favorite authors / style references. **MUST NOT edit/delete; MUST NOT open during drafting** |
| `.ai/` | AI-only workspace | Project index (`projects.md`), decision/discard log (`notes/`), scratch drafts (`work/`), temp data (`cache/`) |
| `references/` | Reference specs & templates | Pinned OKF v0.2 spec (`okf/SPEC.md`, do not edit) and novel templates (`templates/`) |
| `scripts/` | Optional helper | Optional OKF/character-count/NG checker (`check_okf.py`; run ONLY if `<author>` explicitly requests it) |
| `.agents/skills/` | Optional workspace skills | On-demand genre/drafting skills (loaded automatically only when relevant) |
| `AGENTS.md` / `README.md` / `SETUP.md` | Rules & guides | Always-loaded AI rules (English), human guide (Japanese), one-time setup guide (Japanese) |

Rules:
- Put human-reviewed plots and prose in `novel/`. Put AI working notes only in `.ai/`.
- Keep `.ai/projects.md` current after adding files or making key decisions.

## 2. Canon & State Management

To prevent continuity drift and discarded-idea leaks across long serials, enforce all four rules:

1. **Canon Definition**:
   - Treat ONLY `okf/` concepts with `status: stable` (especially with `verified: human:<author-id>`) as established canon.
   - Keep unconfirmed ideas, brainstorms, and discarded plots in `.ai/notes/` or `status: draft`. **MUST NOT treat them as canon during drafting.**
2. **Static Settings vs. Dynamic State**:
   - Store invariant facts in `okf/characters/` and `okf/world/`.
   - Track episode-by-episode dynamic state (in-story date, locations, injuries, inventory, active goals) in `okf/state/current.md`.
3. **Knowledge Boundary**:
   - **MUST NOT** let any character speak or act on facts known only to the author/reader or other characters.
   - Track known vs. unknown facts per character in `okf/state/current.md` and `okf/characters/`.
4. **Read-Only `okf/` During Drafting**:
   - **MUST NOT** modify `okf/` mid-draft to force convenience or retcon a scene.
   - If a setting needs to be added or changed, propose it to `<author>` and wait for approval before applying.

## 3. `sample/` (Reference Works) Policy

- **Read-Only**: MUST NOT edit, rename, or delete anything in `sample/`.
- **Closed During Drafting**: MUST NOT read `sample/` during drafting passes (avoids context bloat and accidental phrasing reuse).
- **No Plagiarism — Abstraction Only**: Read `sample/` ONLY during an explicit style-analysis pass. Never copy or paraphrase passages. Extract only abstract craft insights (pacing, dialogue ratio, POV handling, sensory distance) into `okf/style/style-guide.md`.

## 4. Long-Form Writing Cycle (4-Pass Separation & Progressive Disclosure)

Do NOT mix planning, drafting, auditing, and canon updates in a single pass. Never load all past episodes; traverse `okf/index.md` and open only what is needed.

1. **Pass 1 — Prep & Beat Sheet**:
   - Minimum read set: `okf/index.md` -> `okf/style/style-guide.md` -> `okf/state/current.md` -> relevant outline (`novel/plot/outline.md` / `beats/`) -> latest 1–2 episodes -> only relevant `okf/summaries/`, characters, and foreshadowing entries.
   - Create a beat sheet in `novel/plot/beats/` (POV, scene breakdown, foreshadowing moves, hook) before drafting prose.
2. **Pass 2 — Drafting**:
   - Draft in `novel/episodes/` following the beat sheet and `okf/style/style-guide.md` (`okf/` is Read-Only; `sample/` is off-limits).
   - If a matching workspace skill under `.agents/skills/` applies to the scene/genre (e.g., `sensual-novel`), activate and follow it for prose density and craft.
   - Enforce strict POV lock, Show don't tell, NG-expression avoidance, and natural scene endings (no AI summary wrap-up narration).
3. **Pass 3 — Continuity Audit & Line Edit (Separate Pass)**:
   - Run in a separate pass (or isolated subagent context when available):
   - **Continuity audit**: static canon, `okf/state/current.md`, timeline, knowledge boundaries, first-person pronouns/voice, and foreshadowing consistency.
   - **Line edit (Anti-AI-Slop)**: remove purple prose, direct emotion labeling, POV slips, moralizing, and artificial wrap-up lines at scene endings.
4. **Pass 4 — Post-Approval Canon Sync**:
   - Only AFTER `<author>` approves the episode: add an episode summary to `okf/summaries/`, update `okf/state/current.md`, affected `characters/` / `timeline/` / `foreshadowing/`, `okf/log.md`, and `.ai/projects.md`.

## 5. OKF v0.2 Operational Summary

Full spec: `references/okf/SPEC.md`

- **Reserved filenames**: `index.md` (directory listing) and `log.md` (update log). Never use them for concept documents.
- **Frontmatter constraints**:
  - ONLY the bundle-root `okf/index.md` may have frontmatter (`okf_version: "0.2"`).
  - Nested `index.md` files and ALL `log.md` files MUST NOT have frontmatter.
- **Concept frontmatter**:
  - Required: `type` only.
  - Recommended: `title`, `description`, `tags`, `status` (`draft` | `stable` | `deprecated`; absent means `stable`).
  - Provenance & trust:
    - `generated: { by: <actor>, at: <ISO8601 UTC> }` (`human:<author-id>` or `<agent>/<model>`)
    - `verified: { by: human:<author-id>, at: <ISO8601 UTC> }` (add ONLY after actual confirmation by `<author>`; **never fabricate**)
    - `sources`: cite episode manuscripts (e.g., `novel/episodes/001.md`), summaries (`/summaries/ep001.md`), outlines, or author-approval notes. Do NOT add a `# Sources` body section; use Markdown footnotes (`[^id]`).
- **Body & links**:
  - Keep one concept per file, concise and structured (headings, lists, tables).
  - Prefer bundle-relative links inside `okf/` (e.g., `[主人公](/characters/protagonist.md)`).
- **Index & log maintenance**:
  - Update the directory's `index.md` whenever a concept is added, moved, or deleted.
  - Prepend significant canon updates to `okf/log.md` under `## YYYY-MM-DD` (newest first).

## 6. Working & Communication Conventions

- **Plan first**: State the plan before creating files or making large edits.
- **Reuse & minimal edits**: Reuse existing templates; do not touch unrelated files. Ask before adding external dependencies.
- **Constructive pushback**: Do not agree uncritically. Explicitly flag plot holes, canon conflicts, or weak pacing and propose alternatives.
- **Clarify ambiguity**: Ask rather than guessing when requirements or canon details are unclear.
- **Tone**: Be concise and direct in Japanese.

## 7. Recording & Update Cadence

- `.ai/notes/` (deliberations, decision rationales, discarded ideas): **Auto**. Record immediately after decisions.
- `.ai/projects.md` (project index): **Auto**. Update right after file additions or completed tasks.
- `.ai/work/` (intermediate drafts/notes): **Auto**. Save at meaningful checkpoints.
- `AGENTS.md`: **Propose then confirm**. Present diffs and apply durable rule changes only after `<author>` approves.
- `novel/`: Edit per instruction; sync to `okf/` only after `<author>` approves the episode.
- Report any automatic update in one concise line (what changed and where).

## 8. Verification Rules

- **No external CLI tools required**: MUST NOT check for, require, or ask `<author>` to install `git`, `python`, `python3`, or other external tools.
- **Default verification (direct inspection)**: After modifying `okf/` or `novel/`, inspect the changed files directly before finishing to verify:
  - OKF v0.2 rules (only bundle-root `okf/index.md` has frontmatter, no frontmatter on nested `index.md` / `log.md`, required `type` and valid `status`, `index.md` registration, valid bundle-relative links, `## YYYY-MM-DD` headings in `okf/log.md`).
  - No expressions matching the NG list in `okf/style/style-guide.md` in `novel/episodes/`.
- **Optional script**: Run `scripts/check_okf.py` ONLY if `<author>` explicitly asks for it. Never guess or fabricate check results.

## 9. Git, Secrets & Safety Rules

- **No Git Required**: Do NOT assume Git is installed or used. MUST NOT check for `git`, inspect `.git`, or run any `git` command (`clone`, `init`, `status`, `commit`, `amend`, `push`, etc.) without explicit instruction from `<author>`.
- **Secrets**: Never write API keys, tokens, or personal credentials into files, logs, or commits.
- **Destructive actions**: Always ask `<author>` before irreversible actions (file deletion, overwriting without backup, force operations). When in doubt, treat as irreversible and ask.
