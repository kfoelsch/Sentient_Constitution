# AI Navigation Guide for Sentient Constitution Corpus

**Purpose:** Enable token-efficient AI access to the constitutional corpus while preserving human readability.

**Authority:** These indexes are **derived locators**. Numbered `core_*` files and incorporated adopted implementation text bind. On conflict, source text wins. Indexes cannot narrow core meaning.

---

## Quick Start for AI Assistants

### Before You Read Any File

Use `python3 tools/corpus_lookup.py`. Do not open `id_resolver.json` for meaning — it embeds gloss. Locators point; source binds.

1. **High-pressure or natural-language fact pattern** → `python3 tools/corpus_lookup.py route "QUERY"` or `door CASE_ID`
   - Open the returned `card_path` for the next step (process guidance), then read the binding owner text at `owners[0].href`; `steward_card.href` points back to the card
   - `apply-pack` hydrates owner plus each mandatory read-with (source spans; not gloss)
   - `retrieve "QUERY"` ranks `boundary_chunks.json` locators and source spans (token overlap; never gloss JSON); then `hydrate --file --start --end`. Vector embeddings are postponed indefinitely ([doc_architecture.md](../doc_architecture.md#retrieval-no-vector-embeddings)).
   - Do not treat card prose as a duty

2. **ID, topic, or term** → `python3 tools/corpus_lookup.py resolve QUERY`
   - `CF-15.440`, `CJS-3.125 §13`, `CS-19.305`, `CI-15.210`, `Def.P1`
   - CJS-0.105 §1 topic rows (`CJS-R09` and the topic string) via `topic-route`
   - Chapter Three terms (file + line range; hydrate the source block)
   - Current heading anchors only — `validity --file FILE --anchor '#fragment'`

3. **Authentic span** → `python3 tools/corpus_lookup.py hydrate QUERY`
   - Or `hydrate --file FILE --start N --end M` when the cap requires a smaller range

4. **Then cite the named source.** Do not treat a locator, gloss, or steward card as a duty.

---

## Optimal Reading Patterns

### Pattern 1: Locate, then read

```
Step 1: python3 tools/corpus_lookup.py resolve QUERY
        → file, anchor, line (and topic-route for mandatory read-with)

Step 2: python3 tools/corpus_lookup.py hydrate QUERY

Step 3: If the locator and the source disagree, the source wins
```

### Pattern 2: Definition lookup

```
Step 1: python3 tools/corpus_lookup.py resolve "Proportionality"
        → Get line range for the term

Step 2: python3 tools/corpus_lookup.py hydrate "Proportionality"
        (complete O/M/A/C block)

Step 3: Do not copy definition text into JSON or invent a parallel stack
```

### Pattern 3: Cross-file topic

```
Step 1: python3 tools/corpus_lookup.py topic-route CJS-R09
        → primary owner file(s) + mandatory read-with files

Step 2: Hydrate the owner, then each listed read-with

Step 3: Apply Chapter Two §14.4.4 combined satisfaction; do not skip read-with
```

### Pattern 4: Natural-language fact pattern

```
Step 1: python3 tools/corpus_lookup.py route "QUERY"
        → door (if any), topic row (if any), owners, read-with, edition pin

Step 2: python3 tools/corpus_lookup.py apply-pack "QUERY"
        → authentic spans for owner plus each read-with (cap per span)

Step 3: Cite file + anchor + edition. If locator and source disagree, the source wins.
        Do not treat a locator, gloss, or steward card as a duty.
```

### Pattern 5: Citation / rename audit

```
python3 tools/corpus_lookup.py citator --file FILE [--anchor '#fragment']
python3 tools/corpus_lookup.py validity --file FILE --anchor '#fragment'
```

---

## Chunking Best Practices

### Safe Chunk Boundaries (Split Here)

- After `---` horizontal rules
- Before `### ` or `#### ` headers
- After `</details>` closing tags
- Between definition entries
- At empty lines between major sections

### Unsafe Chunk Boundaries (Never Split Here)

- Inside O/M/A/C component triplets
- Inside `<details>...</details>` blocks
- Inside cross-reference lists
- Inside tables
- Mid-sentence or mid-paragraph

---

## File Access Priority

### Tier 1: Locators (check first)

1. `python3 tools/corpus_lookup.py` — resolve / hydrate / topic-route / door / route / apply-pack / cite / classes / retrieve / citator / validity; `serve` offers the same commands over optional local HTTP at `/v1/{command}`
2. Generated indexes under `ai_corpus/indexes/` — machine input to that CLI, not a duty text
3. `implementation/STEWARD_ENTRY_DOORS.md` — high-pressure next step after `door` (process support)

### Tier 2: Architecture context

4. `README.md` — reading order and common lookups
5. `doc_architecture.md` — file ownership and boundaries
6. `doc_architecture/generated/topic_router_reader_index.md` — human topic map

### Tier 3: Binding source

7. Named `core_*` file or adopted implementation subfile from the locator
8. Mandatory read-with files from the topic row

---

## Current corpus shape (do not use retired filenames)

Chapter Three lives in **band and apex files** (`subcore_03.0*_band_*.md`, `subcore_03.0*_apex_*.md`), with the Chapter Three Part A compass in `core_03.000_definitions_home.md`. Adopted implementation text lives in **folders** (`z_corpus_systems/`, `z_corpus_institutions/`, `z_corpus_forum/`, `z_corpus_joint_structure/`) plus root wrappers. Rights Floor is **Chapter Four** (`core_04.0*_rights_part_*.md`). Standing measurement is **Subcore 10-D**; standing effects are **Subcore 10-F**.

Inventory of current files: `ai_corpus/visualization/dependency_map.mmd` (generated file list, not a citation-weight graph). Citation edges: `crossref_matrix.json` and `section_crossref.json`.

Retired pilots under `ai_corpus/z_subcore_definitions/` are not a lookup path.

---

*This guide enables token-efficient navigation while maintaining the corpus's human-readable plain-language structure.*


## Chapter numbers

Use `tools/architecture/chapter_numbers.json` and `tools/architecture/chapter_crosswalk.json` as the numbering and compatibility sources. Resolve anchors from `ai_corpus/indexes/section_manifest.json` and the real Markdown anchor set; do not guess section numbers from filename digits. Regenerate all derived indexes after a source or registry change. A shared legacy ID without section or file context must retain all destinations.
