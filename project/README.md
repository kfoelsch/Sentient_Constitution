# Project files

Working files for the people who maintain the Sentient Constitution. Readers do not need anything here; start at the [main README](../README.md).

| File | What it is for |
|---|---|
| [VISION.md](VISION.md) | Where the corpus stands and the path to maturity |
| [TODO.md](TODO.md) | Open task list |
| [MEMLOG.md](MEMLOG.md) | Session log of recent decisions and changes |
| [SHELVED.md](SHELVED.md) | Items the custodian has set aside, with why and what reopens them |
| [CONSTITUTIONAL_REGRESSION_SCENARIOS.md](CONSTITUTIONAL_REGRESSION_SCENARIOS.md) | Regression scenario catalog checked by `make scenario-audit` |
| [plans/announcement_readiness_2026-10-20.md](plans/announcement_readiness_2026-10-20.md) | Year-end announcement plan, decision queue, review inventory, and batch log |
| [trials/agent_cooperative_2026-10-20/CASE_PACKET.md](trials/agent_cooperative_2026-10-20/CASE_PACKET.md) | Fictional cooperative trial packet; separate desk walkthrough and dependency hashes; fresh-session execution pending |
| [reviews/announcement_interlocks_B04_2026-10-20.md](reviews/announcement_interlocks_B04_2026-10-20.md) | First three full implementation-file reviews, source baseline, fixes and open hybrid-body question |
| [plans/](plans/) | Working plans for larger changes |
| [procedures/](procedures/) | Step-by-step procedures for agents, such as [pushing and merging from a Claude Code session](procedures/claude_code_git.md) and [structural migrations](procedures/structural_migration_procedure.md) |
| [plain_language/](plain_language/) | Plain-language companion for each Article (`Article_<numeral>_plain_language.md`). Not binding; the `core_*` files are |

How to contribute: [CONTRIBUTING.md](../CONTRIBUTING.md).

Keep the repository root for the public door and the numbered corpus. Plain-language companions, drafts, and WIP files go here, not in the root. Git bundles (`*.bundle`) never belong in the repository, and no file may exceed 1 MB (`make file-size-audit`). `make root-layout-audit` (part of `make regression`) fails on strays; `python3 tools/root_layout_audit.py --fix` moves plain-language files and repairs their links.
