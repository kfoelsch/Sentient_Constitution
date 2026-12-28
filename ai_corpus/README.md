# AI-Optimized Corpus Mirror

**Status:** Derived locators. Not binding.
**Source of Truth:** The numbered `core_*.md` files and incorporated adopted corpus files remain authoritative. The root `corpus_joint_structure.md` file is a compatibility wrapper whose substantive text is in `z_corpus_joint_structure/` subfiles.

## Purpose

This directory provides machine-readable **locators** for `python3 tools/corpus_lookup.py`. Assistants should use that CLI (see [`AI_NAVIGATION_GUIDE.md`](AI_NAVIGATION_GUIDE.md)); they should not treat index JSON, including gloss, as duty text.

1. **ID resolver** for family/section IDs, CJS-0.105 §1 topics, and Chapter Three terms (CLI input; may embed human-editor gloss)
2. **Section manifest** for heading line ranges
3. **Cross-reference graphs** (file-to-file and section-to-section)
4. **Definition registry** for Chapter Three locations

Indexes **point**. They do not restate duties. On conflict, root source files always prevail.

## Authority Stack

1. **Authoritative:** Numbered `core_*.md` files, adopted implementation root files, and adopted implementation subfiles
2. **Derived (this directory):** AI locators and indexes
3. **On conflict:** Root directory files always prevail

## Directory Structure

```
ai_corpus/
├── README.md                    # This file
├── AI_NAVIGATION_GUIDE.md       # Reading patterns
├── QUICK_REFERENCE.md           # Lookup cheatsheet
├── MAINTENANCE.md               # Regeneration
├── z_subcore_definitions/                 # Retired pilots (do not use)
├── indexes/                     # Navigation indexes
│   ├── id_resolver.json        # Compact locator (CLI input; not duty text)
│   ├── section_manifest.json   # Heading line ranges
│   ├── definition_registry.json
│   ├── crossref_matrix.json    # File-to-file (compact tables; read via tools/crossref_matrix_format.py)
│   └── section_crossref.json   # Section-to-section (compact tables; read via tools/section_crossref_format.py)
├── visualization/
│   └── dependency_map.mmd      # Generated file inventory
└── schemas/
```

## Update Procedure

When source files change:

1. Edit authoritative source files (`core_*.md`, adopted implementation root files, or adopted implementation subfiles)
2. Run: `make ai-corpus-sync` (regenerates this directory)
3. Commit both source and derived files together
4. Never edit this directory directly — always regenerate from source

## Human Readability Note

The files in this directory are optimized for machine parsing. Humans should continue reading the plain-language source files in the root directory. The corpus-wide mandate for "plain language with low jargon" applies only to the authoritative source, not these derived indexes.
