---
title: Wiki Log
---

# Wiki Log

- [2026-12-28 23:20] FEAT: Merge Authentic Travel Master Pack (Domestic 6 + Overseas 6 + Taiwan 5 = 17 AL Qs ➔ 122 Total Qs · 216 Dictionary)
  - Upgraded `survey-overseas-travel` with the user's authentic 2025-10-20 original stories (Jeju Island, Gangwon-do Lighthouse/Fireworks/King Crab & Sauvignon Blanc★★, Vietnam Beach Resort/Massage, Japan USJ) + recent Taiwan family trip (Jiufen postcard view, Kavalan whisky, Oolong tea, weather adjustment, TSMC/semiconductor reflection, last-day family recharge★★) + full 5-Story Strategy Sheet & 15 new dictionary entries (`216 total`), verified **9/9 EDD ALL GREEN**, and synced `Report` & `MyWiki`.

- [2026-12-28 22:57] FEAT: Add 5 Domestic Travel AL Questions (Jeju · Gangwon Drive · Packing · Busan Fireworks · Lost Car Keys ➔ 116 Total Qs · 201 Dictionary)
  - Expanded `survey-overseas-travel` from 6 to **11 AL questions (Overseas 6 + Domestic 5)** using existing personal stories across Beach/Cafe/Music + YouTube AL expressions, updated strategy sheet, expanded `dictionary_data.js` to **201 expressions**, verified **9/9 EDD ALL GREEN**, and synced `Report` & `MyWiki`.

- [2026-12-27 08:36] FEAT: Merge Priority-1 Overseas & Domestic Travel AL (6 Qs ➔ 111 Total Qs) & Expand Dictionary to 196 Expressions
  - Upgraded `survey-overseas-travel` to **🥇 Priority 1 (`ChatGPT + YT AL`)** with 6 AL questions (Japan USJ Super Nintendo World★, Vietnam Beach Resort & Massage★, Travel Philosophy, Vietnam Taxi Language Barrier★, Domestic Jeju/Gangwon vs Overseas Comparison★, First Overseas Trip Recommendation) + full `strategy_sheet` (IH vs AL philosophy + 3 AL formulas) + 12 new dictionary entries (`196 total`), verified 7/7 EDD ALL GREEN, and pushed both repos.

- [2026-12-27 08:28] FEAT: Merge Priority-1 Vacation at Home AL (12 Qs ➔ 108 Total Qs) & Expand Dictionary to 180+ Expressions
  - Upgraded `survey-house-staycation` to **🥇 Priority 1 (`ChatGPT + YT AL`)** with 12 Vacation at Home AL questions (`C1 Home & Neighborhood` · `C2 Vacation at Home` · `C3 Daily & Family Life` · `C4 19th-Floor Fire Alarm False-Alarm★★`), full `strategy_sheet` (4-Combo Core Stories, 10 Power Sentences, 4-Step Practice Strategy), and 0% PII sanitization (`Pangyo` ➔ `a modern tech city near Seoul`).
  - Expanded `dictionary_data.js` with `homebody`, `Don't get me wrong`, `peace of mind`, `false alarm`, `evacuate`, `malfunction`, etc., verified 7/7 EDD ALL GREEN, and synced `Report` & `MyWiki`.

- [2026-12-27 08:05] FEAT: Merge Priority-1 Cafe AL (12 Qs ➔ 100 Total Qs) & Add Built-in 170+ OPIc Expression Dictionary
  - Upgraded `survey-cafe-cooking` to **🥇 Priority 1 (`ChatGPT + YT AL`)** with 12 Cafe AL questions (`Q1`~`Q10` Alone/Coworkers/Family + 10-Year Friend Reunion Burnout★★ + RolePlay `Q11`~`Q12`, preserving Cooking PPT as `Q13`) ➔ **11 Themes · 100 Expected AL Questions** total.
  - Built `study/opic/my-story/dictionary_data.js` (170 curated AL expressions + YouTube 90 expressions) and added 1-tap click-to-lookup dictionary modal (Korean meanings, 🔊 TTS, live `dictionaryapi.dev` IPA/English lookup, Naver/Daum/Cambridge 1-tap links) in `study/opic/my-story/index.html`.

- [2026-12-26 21:50] FEAT: Merge Priority-1 ChatGPT AL + YouTube AL Expressions into My OPIc Story Bank (11 Themes · 89 Questions)
  - Applied strict 2-tier merge policy across `KIHOKIL/Report/study/opic/my-story/` (`stories.json`, `stories_data.js`, `index.html`) and mirrored to `MyWiki/_sources/Study/Opic/My-Story/00_My_OPIc_Story_Bank_Seed.md`:
    - **Priority 1 (`🥇 ChatGPT + YT AL`, 67 Qs):** `intro-kai` (2 Qs, ChatGPT AL primary), `survey-music` (20 Qs · 7 Combos), `survey-movie` (15 Qs · 5 Categories), `survey-park` (15 Qs · 5 Categories), `survey-beach` (15 Qs · 5 Categories) — all grammar-checked & 0% PII verified.
    - **Priority 2 (`🥈 오픽노잼 PPT + YT AL`, 22 Qs):** `survey-house-staycation` (4), `survey-overseas-travel` (3), `survey-cafe-cooking` (2), `unexpected-pack` (6), `roleplay-master` (4), `toolkit-fillers-escape` (3) retained cleanly as fallback until ChatGPT packs arrive.

- [2026-12-26 21:35] CI + MAINTENANCE: Wire 7-Gate OPIc v3.0 EDD & 5-Gate TechStudy EDD into GitHub Actions CI & Unified Maintenance Loop (7/7 ALL GREEN)
  - Upgraded `KIHOKIL/Report/.github/workflows/sys_opic_study_ci.yml` (`Report EDD & Maintenance CI Gatekeeper`) to trigger on all OPIc/MyStory/TechStudy/PWA paths and run all 3 suites (`test_opic_study_edd.py`, `test_opic_upgrade_edd.py`, `test_tech_study_edd.py`).
  - Upgraded `MyWiki/scripts/run_maintenance_loop.py` from 5/5 to **7/7 Suites ALL GREEN** (added Check #6 `7-Gate OPIc v3.0 Upgrade EDD`, Check #7 `5-Gate TechStudy EDD`, and `agent_opic_mystory.yml` Owner-Only/`[MyStory]` static guard).

- [2026-12-26 10:25] FEAT + ORGANIZE: OPIc Study v3.0 Upgrade (Dedup · 2-Pass Grammar QA · Overall Expression Bank · Independent My OPIc Story Bank · PWA + 1-Sec Quick Capture · 5-Gate EDD)
  - Upgraded `KIHOKIL/Report/scripts/opic_youtube_agent.py` with YouTube `video_id` duplicate blocking, 2-Pass Grammar QA Gate, and auto-generated `study/opic/overall.html` (72 unique expressions across 6 functional categories).
  - Extracted & purified 11 IH➔AL personal stories from `오픽노잼 (1).pptx` (134 slides) into `KIHOKIL/Report/study/opic-my-story/` (2-mode shadowing: Story Focus + Full Continuous Playlist), `scripts/opic_mystory_agent.py` (`[MyStory]` IssueOps), and mirrored to `MyWiki/_sources/Study/Opic/My-Story/00_My_OPIc_Story_Bank_Seed.md`.
  - Added PWA (`manifest.json`, `sw.js`, 192/512px icons), mobile Bottom 5-Tab Bar, and 1-Second Direct GitHub Issue Quick Capture (`assets/pwa_shell.js`), verified via `test_opic_upgrade_edd.py` (5/5 PASS), `test_opic_study_edd.py` (100/100 PASS), and `run_maintenance_loop.py` (5/5 ALL GREEN).

- [2026-12-13 23:52] STUDY + ORGANIZE: Publish Tech Study Archive #3 (`TIM/TCM PHY Sizing · DCI-to-UL Zero-IPC & UCI-on-PUSCH MSP/HW Split`) & Run `wiki-organize`
  - **Step 1 (`wiki-ingest`):** Generated `KIHOKIL/Report/tech-research/studies/2026-12-13_tim-tcm-sizing-dci-ul-zero-ipc-and-uci-on-pusch-/` (`index.html`, `notes.md`, `data.json`), mirrored to `MyWiki/_sources/Study/Modem-CPU-Architecture/03_FullStack-SW-and-RTOS/20261213_tim-tcm-sizing-dci-ul-zero-ipc-and-uci-on-pusch-.md`, linked in [[Projects/Modem-CPU-Optimization]], and registered in `.manifest.json` (57 entries).
  - **Step 2 (`Glossary & Index Sync`):** Expanded `references/modem-phy-glossary.md` by 7 terms (`UCI`, `K0/K1/K2`, `Demand Paging`, `Overlay`, `Late-Binding`, `Puncturing`, `RVC`) → synced `glossary.json`/`glossary_data.js`, and rebuilt `_sources/` indexes (121 files: Study 73).
  - **Step 3 (`wiki-lint & Maintenance Loop`):** Verified `test_tech_study_edd.py` (5/5 PASS) and `run_maintenance_loop.py` (5/5 ALL GREEN), then pushed `Report` & `MyWiki` to GitHub.

- [2026-12-13 23:42] ORGANIZE: Execute Full 3-Step `wiki-organize` Pipeline (Manifest Sync · Cross-Link · Index · 5/5 Maintenance Loop)
  - **Step 1 (`wiki-ingest`):** Verified `_raw/` (0 pending drafts), registered 2 new TechStudy archive notes (`20261213_arm-a55-to-c1nano-r82-custom-cpu-and-core-qa.md`, `20261213_scu-and-noc-modem-architecture.md`) in `.manifest.json` (56 entries total), and linked them in [[Projects/Modem-CPU-Optimization]].
  - **Step 2 (`generate-index`):** Rebuilt all 6 `_sources/` subfolder indexes and master `_sources/_index.md` (120 source files: Study 72, News 27, Projects 14, Books 4, Clippings 3).
  - **Step 3 (`wiki-lint & Maintenance Loop`):** Audited 130 knowledge pages (`broken_links=0`, `missing_frontmatter=0`, `orphans=0`) and verified 5/5 suites ALL GREEN (`run_maintenance_loop.py`).

- [2026-12-13 23:35] UPDATE: Finalize Option A Titles (`1+4`, Remove `1CC` from Task 1) & 41-Person + Tech TL Governance Roster (`Power KPI 3` · `Direct PMO 3` · `5 Groups 35`)
  - Updated Report #B4 (`MyWiki` & `KIHOKIL/Report`), `synthesis/6g-cross-layer-modem-architecture-strategy.md`, `Report/tech-research/index.html`, `Report/README.md`, and `hot.md` with anonymized public-safe roles (`기술 TL(간사)`, `직속(PMO·아키텍처 3명)`, `Power KPI(3명)`), `180.4~188.6 PM` schedule, and Multi-RAT SW Reuse / Power KPI DVFS scope inside `과제 0`.

- [2026-12-13 23:20] ORGANIZE: Upgrade 2027 Proposal to `1 Common (과제 0) + 4 Sub-Projects` & Add Phase 1 ("첫 단추", 12-Week) Evaluation Tooling & 6-Step Execution Guide
  - **Step 1 (`wiki-ingest` & Synthesis):** Upgraded Report #B4 Markdown (`20261209_6G_Cross_Layer_PreStudy_Setup_Confluence_and_Executive_Proposal.md` Part 3 & Section 3.5) and [[synthesis/6g-cross-layer-modem-architecture-strategy]] with `[과제 0 · 공통]` (Full-Stack A55 diagnosis · Evaluation/ROI · Interface Contract integration within existing 35 engineers) and Phase 1 ("첫 단추", 2027.01~03) 6-category Evaluation Tool Stack + Step 1~6 execution sequence.
  - **Step 2 (`generate-index` & Report Sync):** Updated `KIHOKIL/Report/tech-research/modem-cpu-opt/prestudy-setup-guide.html`, `tech-research/index.html`, `Report/README.md`, and regenerated `_sources/` indexes.
  - **Step 3 (`wiki-lint & Verification`):** Ran `run_maintenance_loop.py` (5/5 ALL GREEN) and `test_tech_study_edd.py` (5/5 PASS), then synced both `KIHOKIL/Report` and `KIHOKIL/MyWiki` to GitHub.

- [2026-12-13 23:12] FEAT: Finalize 2027 Official Pre-Study Proposal (4 Sub-Projects, 35-Person Jan–Nov PM Plan, 6-Axis Evaluation/ROI & Business Impact) across MyWiki & Report
  - Added Part 3 (`2027 Official Proposal`) to Report #B4 Markdown (`20261209_6G_Cross_Layer_PreStudy_Setup_Confluence_and_Executive_Proposal.md`) and added default Tab `🏆 2027 공식 과제 제안서` with 1-click copy to `KIHOKIL/Report/tech-research/modem-cpu-opt/prestudy-setup-guide.html`.
  - Synced `synthesis/6g-cross-layer-modem-architecture-strategy.md`, `Report/tech-research/index.html`, `Report/README.md`, `hot.md`, and `_sources/_index.md`.

- [2026-12-13 22:22] STUDY: Publish Tech Study Archive #1 (`ARM A55~C1-Nano/R82 + Custom vs ARM + 6 Core Q&A`) & Expand Glossary to 103 Terms
  - Generated `KIHOKIL/Report/tech-research/studies/2026-12-13_arm-a55-to-c1nano-r82-custom-cpu-and-core-qa/index.html` and mirrored to `MyWiki/_sources/Study/Modem-CPU-Architecture/01_CPU-Core-and-ISA/20261213_arm-a55-to-c1nano-r82-custom-cpu-and-core-qa.md`.
  - Expanded `references/modem-phy-glossary.md` to 103 unique entries (`MTE`, `PAC`, `MPU/MMU`, `SVE2`, `SME2`, `NEON`, `SIMD`, `Thumb/Thumb-2`, `LLVM`, `LTO/PGO`, `AArch64/32`) and synced to `Report/tech-research/assets/glossary.json` & `glossary_data.js`.

- [2026-12-13 18:40] FEAT: Document & Sync `[TechStudy]` Interactive Report Q&A/Study IssueOps Pipeline (`KIHOKIL/Report` ↔ `MyWiki`)
  - Updated [[Projects/Report-Hub]], `hot.md`, and `log.md` to record `agent_tech_study.yml`, `scripts/tech_study_agent.py`, `tests/test_tech_study_edd.py` (5/5 PASS), and the interactive intake form + dynamic archive on `tech-research/index.html`.

- [2026-12-13 16:23] ORGANIZE: Consolidate Full Research Synthesis, Sync Tech Study Report Hub & Glossary, and Run `wiki-organize`
  - **Step 1 (`wiki-ingest` & Synthesis):** Created [[synthesis/6g-cross-layer-modem-architecture-strategy]] uniting Track A (`Report #A1`) and Track B (`Reports #B1~#B4`), deduplicated and expanded `references/modem-phy-glossary.md` (`DFE`, `LMAC`, `MIF`, `SM/FEM`, `RF MCU`, `IRAT HO`, `RAT-Agnostic HAL`, `Stage Manager`, `MSP/MVP`, `ARB`), and registered all new Study & OPIc (`2026-12-12`, `2026-12-13`) sources in `.manifest.json`.
  - **Step 2 (`generate-index` & Report Sync):** Added Executive Synthesis overview banner to `KIHOKIL/Report/tech-research/index.html`, synced `glossary.json` & `glossary_data.js`, and rebuilt all `_sources/` indexes (118 source files total: Study 70, News 27, Projects 14, Books 4, Clippings 3).
  - **Step 3 (`wiki-lint & run_maintenance_loop.py`):** Verified 130 knowledge pages (`broken_links=0`) and 5/5 maintenance suites ALL GREEN, then pushed `MyWiki` & `KIHOKIL/Report` to GitHub.

- [2026-12-13 16:18] ENHANCE: Update Report #B4 & Concept Graph with Multi-RAT Risks, 6 Hidden Landmines & 6-Group Gray-Zone ARB Governance (`F-01~F-15`)
  - **Report #B4 (`MyWiki` & `KIHOKIL/Report`):** Expanded Confluence Master Page, Setup Methodology (6 Principles), and Executive Proposal with Multi-RAT (`4G+5G+6G+NTN` Cache Locality, `IRAT HO` time-domain race conditions, SW Reuse/DRAM exhaustion), 6 Hidden Architectural Landmines (Thermal-DVFS Governor, HW Resource Arbiter, Unified Wall-Clock Time-Tag, AI-Native memory isolation, MPU fault isolation, non-intrusive DMA logging), Conway's Law Gray-Zone `Cross-Layer ARB` governance, and Functional Tasks `F-13~F-15` (15 tasks total).
  - **Concept & Index Sync:** Updated [[concepts/modem-deterministic-memory-and-decoupling]], `_sources/Study/_index.md`, `hot.md`, and verified link integrity + EDD suite.

- [2026-12-09 23:42] ORGANIZE: Execute Full 3-Step `wiki-organize` Pipeline across Modem CPU (`#B1~#B4`) & Pre-6G MIMO (`#A1`)
  - **Step 1 (`wiki-ingest`):** Distilled [[concepts/modem-deterministic-memory-and-decoupling]], [[concepts/pre6g-mimo-8rx-4tx-architecture]], [[entities/qualcomm-hexagon-mdsp]], and [[entities/riscv-modem-subsystem]]; updated [[Projects/Modem-CPU-Optimization]], [[Projects/Pre6G-8Rx4Tx-Demo]], [[Projects/Report-Hub]], and `.manifest.json`.
  - **Step 2 (`generate-index`):** Archived duplicate untracked RISC-V draft to `_raw/_archived/` and synchronized `_sources/_index.md` & 6 subfolder indexes (116 source files total: Study 68, News 27, Projects 14, Books 4, Clippings 3).
  - **Step 3 (`wiki-lint & cross-link`):** Updated `index.md`, `hot.md`, `log.md`, and executed unified 5-suite `run_maintenance_loop.py` verification.

- [2026-12-09 23:36] FEAT: Publish Report #B4 — 6G Cross-Layer Pre-Study Setup Playbook, Confluence Master Page & Executive Proposal + 12 Functional Tasks
  - **MyWiki Master Doc:** Created `_sources/Study/Modem-CPU-Architecture/05_Optimization-Methodology/20261209_6G_Cross_Layer_PreStudy_Setup_Confluence_and_Executive_Proposal.md` consolidating `5:3 Core & 75:25 L3` root-cause diagnosis, 5 setup principles, 30-min per-layer interview script, Confluence copy-paste master page, and Executive Proposal + 12 Functional Tasks (`F-01~F-12`) for Team Director & Head of Development.
  - **Web Report #B4 (`KIHOKIL/Report`):** Published `tech-research/modem-cpu-opt/prestudy-setup-guide.html` with 1-click clipboard copy buttons, linked live on `tech-research/index.html`, `a55-transition-roadmap.html`, and `Report/index.html` (`5 Reports`).

- [2026-12-09 22:45] FEAT: Open `_local_only/` 8×Cortex-A55 Strategy & 4 Quantitative Audits as Tracked Study Docs & Publish Report #B3 (`KIHOKIL/Report`)
  - **MyWiki Promotion:** Promoted `_local_only/` contents into tracked `_sources/Study/Modem-CPU-Architecture/05_Optimization-Methodology/20261209_8xA55_Transition_Strategy_MSP_MVP_and_TF_Roadmap.md` and `20261209_8xA55_4_Quantitative_Audits_Playbook.md`.
  - **Web Report #B3 (`KIHOKIL/Report`):** Published Light Editorial interactive report `tech-research/modem-cpu-opt/a55-transition-roadmap.html` (4 tabs: 8×A55 5+3 Diagnosis, Horizon 1–3 & MSP/MVP 6 Checkpoints, 4 Quantitative Audits, 15–20 TF & M1–M24 Roadmap), linked live on `tech-research/index.html`, `modem-cpu-opt/index.html`, and `Report/index.html` (`4 Reports`).

- [2026-12-07 06:07] FEAT: Consolidate Final Report #B1 (ARM Cortex-A55 & Pre-6G 3 Challenges) & Final Report #A1 (Pre-6G 8Rx/4Tx Master Report — Wiki + Light Editorial Web)
  - **Report #B1 Enhanced (`99/100 PASS`, 0% Leak):** Integrated ARM `Cortex-A55` microarchitectural constraints (8-stage in-order, no native TCM, DSU L3 way-partitioning & `cpuidle` trade-offs) and 3 Pre-6G (`DL 400MHz 8Rx Rank 8` / `UL 4Tx Rank 4`) Code-Red CPU challenges into `_sources/Study/Modem-CPU-Architecture/04_Competitor-Benchmarking/20261206_Global_Modem_CPU_Benchmarking_Qualcomm_MediaTek_AppleC1_ARM.md` and `KIHOKIL/Report/tech-research/modem-cpu-opt/index.html`; updated internal-only analysis strictly in `.gitignore`-blocked `_local_only/`.
  - **Report #A1 Master Consolidated (`100/100 PASS`, 0% Leak):** Synthesized all 4 Pre-6G MIMO study notes + 2026-12 `3GPP Rel-19 (TR 38.901 RP-234018)` / `Rel-20 (TR 38.914, RP-251881)` freshness check into `_sources/Study/Pre-6G-MIMO/05_Demo-Testbed-KPI/20261206_Pre6G_8Rx_DL_Rank8_4Tx_UL_Rank4_Consolidated_Report.md` and published Light Editorial interactive web report at `KIHOKIL/Report/tech-research/pre6g-mimo/index.html` (linked live on `tech-research/index.html` & `Report/index.html` `3 Reports`).
  - **Glossary Deduplication & Sync:** Removed duplicate RISC-V entries in `references/modem-phy-glossary.md`, added `DSU / MPAM`, and synced `glossary.json` & `glossary_data.js`.

- [2026-12-06 20:14] FEAT: RISC-V Modem Scalar/Vector Subsystem Deep Research (`Report #B2`, 98/100 Verified) & Glossary Expansion (69+ terms)
  - **Public Deep Research Report (`Report #B2`):** Created `_sources/Study/Modem-CPU-Architecture/01_CPU-Core-and-ISA/20261206_RISCV_Scalar_Vector_Modem_Subsystem_Deep_Research.md` covering `RVV 1.0`/`VLEN`, SiFive `VCIX`/Andes `ACE`, `CLIC`(`Smclic`/`mnxti`) vs `PLIC`, `Zcb/Zcmp/Zcmt` vs ARM Thumb-2, `N-Trace`/`E-Trace`, and `Embedded Rust (no_std: RTIC/Embassy)` (**98/100 PASS**, 0% internal leak).
  - **Dark Silicon Web Report (`KIHOKIL/Report`):** Published `tech-research/modem-cpu-opt/riscv-modem-subsystem.html` with inline glossary tooltips & drawer, linked live on `tech-research/index.html`.
  - **Glossary Sync:** Upserted 12 new RISC-V/Rust acronyms into `references/modem-phy-glossary.md` and synced to `Report/tech-research/assets/glossary.json` & `glossary_data.js`.

- [2026-12-06 20:00] FEAT: Single-Source-of-Truth Modem/PHY Glossary (`references/modem-phy-glossary.md`, 48 terms) & Interactive Web Tooltip/Drawer Engine
  - **Central Glossary:** Created [[references/modem-phy-glossary]] (4 categories: CPU/DSP, Memory/TCM, RTOS/IPC, 3GPP MIMO/Security) and registered in `index.md` + collapsible mini-glossary in Report #B1 Markdown.
  - **Web Automation & UX (`KIHOKIL/Report`):** Created `scripts/sync_glossary_to_report.py` generating `tech-research/assets/glossary.json` & `glossary_data.js` (HTTPS + `file:///` compatible) and built Dark Silicon `glossary_widget.js`/`css` (inline hover/tap tooltips + searchable slide-over drawer) mounted on `tech-research/index.html` and `tech-research/modem-cpu-opt/index.html`.
  - **Permanent Protocol:** Embedded `Mandatory Glossary & Acronym Support Protocol` in `AGENTS.md` and `GEMINI.md`.

- [2026-12-06 19:53] FEAT: Global 4-Vendor Modem CPU Deep Research Benchmarking (Report #B1) & Mandatory 100-Pt Verification Rubric
  - **Public Deep Research Report:** Created `_sources/Study/Modem-CPU-Architecture/04_Competitor-Benchmarking/20261206_Global_Modem_CPU_Benchmarking_Qualcomm_MediaTek_AppleC1_ARM.md` covering Qualcomm Hexagon (`mDSP` X75~X85), MediaTek (`MIPS + Coresonic SIMT` M80~M90/T900/T930 + Fact-Check Audit), Apple (`C1 ➔ C1X ➔ C2` 2026), and ARM Cortex-R82 / Exynos 5400/5410 (**Verified 99/100 PASS**, 0% internal leak).
  - **Dark Silicon Web Report (`KIHOKIL/Report`):** Published interactive `tech-research/modem-cpu-opt/index.html` (`Report #B1`) and linked live on `tech-research/index.html`.
  - **Permanent Governance:** Embedded **Mandatory Deep Research Verification Rubric (100-Point 5-Pillar Gate)** into `AGENTS.md` and `GEMINI.md`; isolated internal company comparison strictly inside `.gitignore`-blocked `_local_only/`.

- [2026-12-06 14:15] FEAT: Scaffold Two Flagship Modem/PHY Tech Study & Engineering Projects (Folder Structure & Lifecycle Roadmaps)
  - **Track A (`Pre-6G MIMO — 8Rx DL Rank 8 & 4Tx UL Rank 4`, FR1 + FR3):**
    - Created 5-stage study skeleton `_sources/Study/Pre-6G-MIMO/` (`01_Standards-and-Spectrum` ~ `05_Demo-Testbed-KPI`) + `README.md`.
    - Created 5-phase execution skeleton `_sources/Projects/Pre6G-8Rx4Tx-Demo/` (`01_Setup_Charter_and_TASC` ~ `05_Closure_and_Retrospective`) + `00_Project_Roadmap_and_Checklist.md` (`visibility/internal`).
    - Registered master hub [[Projects/Pre6G-8Rx4Tx-Demo]].
  - **Track B (`Modem Full-Stack SW & CPU Subsystem Profiling · Competitor Benchmarking · Optimization`, L1+L2+L3 Integrated):**
    - Created 5-stage study skeleton `_sources/Study/Modem-CPU-Architecture/` (`01_CPU-Core-and-ISA` ~ `05_Optimization-Methodology`) + `README.md`.
    - Created 5-phase execution skeleton `_sources/Projects/Modem-CPU-Optimization/` (`01_Setup_Scope_and_Metrics` ~ `05_Verification_and_Closure`) + `00_Project_Roadmap_and_Checklist.md` (`visibility/internal`).
    - Registered master hub [[Projects/Modem-CPU-Optimization]].
  - **Web Portal Scaffolding (`KIHOKIL/Report`):** Initialized `tech-research/pre6g-mimo/` and `tech-research/modem-cpu-opt/` public report directories; synced `_sources/_index.md` (106 total source files).

- [2026-12-06 13:30] CHORE: Wiki-Organize Full Pipeline + Unified Maintenance Loop Verification
  - **Step 1 (Ingest):**
    - Distilled `_sources/Study/Opic/임지혜/20261206/오픽_자유시간_돌발주제_AL공략_임지혜.md` (`MjCcqV2QP3M`), `_sources/Study/Opic/임지혜/20261206/오픽_fashion-al-jihye.md` (`y1BwpQ-KRvM`), `_sources/Study/Opic/임지혜/20261206/오픽_technology-al-jihye.md` (`LuDMmBO_PdQ`, auto-mirrored via IssueOps), `.agents/skills/html-style-picker/SKILL.md`, `scripts/run_maintenance_loop.py`, and `_sources/Books/Future-Insight/20261129_리더의_용기_Dare_to_Lead_조직문화_적용.md` (Issues #12~#15).
    - **Created:** [[entities/hackers-jihye]], [[concepts/opic-al-shadowing-strategy]], [[skills/html-style-picker]], [[projects/Report-Hub]].
    - **Updated:** [[concepts/issueops]], [[concepts/eval-driven-development]], [[concepts/psychological-safety-leadership]], [[concepts/opic-mbc-framework]], [[entities/hackers-chloe]], [[skills/wiki-organize]], [[references/AI-Tools/ai-agent-skills-catalog]].
  - **Step 2 (Generate-Index):** Executed `scripts/generate_index.py` across all 6 `_sources/` directories (total 102 source files: Books 4, Clippings 3, News 27, Projects 12, Study 56, Work-Ideas 0).
  - **Step 3 (Wiki-Lint & Unified Maintenance Loop):** Synchronized `index.md`, `.manifest.json`, `log.md`, and `hot.md`; executed `scripts/run_maintenance_loop.py` verifying all 5 cross-repo suites (MyWiki Book Note 15-TC EDD, NewsSummarizer Pytest, Cross-Repo YAML & Issue Non-Interference, Knowledge Graph Wikilinks, Report OPIc Study 15-TC EDD).

- [2026-11-30 00:25] CHORE: Wiki-Organize 3-Step Pipeline Execution (Comprehension Bottleneck, Multi-Book IssueOps & Eval Suite)
  - **Step 1 (Ingest):**
    - Distilled `_sources/Study/AI-Lectures/실밸개발자/20261130_Understanding_Bottleneck_and_Into_Skill/01_Understanding_Bottleneck_and_Skills_Master_Notes.md` (`G1JkA_W-dYM`), `_sources/Study/AI-Lectures/실밸개발자/20261108_2ndBrain_and_Eval/01_Meta_Senior_2ndBrain_and_Eval_Notes.md`, `_sources/Books/Future-Insight/20261129_리더의_용기_Dare_to_Lead_조직문화_적용.md`, and `_sources/Books/📐_모바일_다중도서_독서노트_자동화_Design_Doc.md`.
    - **Concepts Created/Updated:** [[concepts/comprehension-bottleneck]], [[concepts/eval-driven-development]], [[concepts/psychological-safety-leadership]], [[concepts/issueops]], [[concepts/cognitive-overload]].
    - **Entities Created:** [[entities/into-skill]], [[entities/visualize-skill]], [[entities/chief-of-staff-skill]], [[entities/second-brain-eval-kit]].
    - **Reference Updated:** [[references/AI-Tools/ai-agent-skills-catalog|AI 에이전트 스킬 & 도구 카탈로그]] (12 installed skills in `.agents/skills/` registered).
  - **Step 2 (Generate-Index):** Executed `scripts/generate_index.py` across all 6 `_sources/` directories (total 98 source files: Books 4, Clippings 3, News 27, Projects 12, Study 52, Work-Ideas 0).
  - **Step 3 (Wiki-Lint & Link):** Synchronized master `index.md`, `.manifest.json`, `log.md`, and `hot.md`; verified zero broken wikilinks and full frontmatter compliance.

- [2026-11-08 21:10] FEAT: Meta Astryx (`meta/astryx`) Deep Architecture Analysis & 2nd Brain / Eval Full Suite
  - **Meta Astryx Study & Entity:** Created `_sources/Study/Agentic-Engineering/Meta-Astryx/20261108_Meta_Astryx_Architecture.md` and [[entities/meta-astryx|Meta Astryx (meta/astryx)]] analyzing its 4 Agent-Native pillars: pipe-delimited ultra-dense `AGENTS.md` + `--dense` CLI, `pnpm specs:for <path>` bidirectional Knowledge Contracts (`authority: draft | current | archived`), semantic trigger review routing (`review-applicability:v1`), and `internal/vibe-tests` (5 Checker Protocol invariants + 10-turn context degradation curve `/vibe-test --degradation`).
  - **Meta Senior 2nd Brain & Eval Lecture Suite (`AyKq4zFfrlc`):** Built 8-format study suite in `_sources/Study/AI-Lectures/실밸개발자/20261108_2ndBrain_and_Eval/` including Bento Grid PPTX (`08_Bento_Grid_Presentation.pptx` with concentric rounded rectangle curved accent bars & COM visual QA) and CV-extracted Instructor Original Slidebook (`09_Instructor_Original_Slides_Book.pdf` & `10_Instructor_Original_Slides_Deck.pptx`, 68 slides).
  - **Skill Ecosystem Upgrade:** Integrated Bento curved PPTX, PowerPoint COM visual QA, and CV slide extraction across `doc-visualizer-suite`, `lecture-html-curator`, `youtube-summarizer`, `presentation-slides`, and `slide-video-pipeline`.
  - **Galaxy To-Do Sync:** Added `done` subcommand to `scripts/galaxy_todo_sync.py` and marked Tasks #1, #5, and #7 as completed in Google Tasks.

- [2026-10-29 22:00] FEAT: Spec-Driven Development (SDD) & Harness Framework Deep Ingestion
  - **Source Material:** YouTube `v6UAPUnOSxA` (실밸개발자, 61분) & GitHub `jha0313/harness_framework`.
  - **Knowledge Note:** Created `_sources/Study/AI-Lectures/실밸개발자/20261029_Spec_Driven_Development/AI_시대_새로운_패러다임_Spec_Driven_Development_실밸개발자.md` (30KB+, 25개 챕터 전수 Zero-Loss 분석, TDD 한계 및 SDD 5단계 루프, 5대 멘탈 모델).
  - **Harness Framework Analysis:** Deconstructed `CLAUDE.md`, `docs/PRD.md`, `docs/ARCHITECTURE.md`, `docs/ADR.md`, `docs/UI_GUIDE.md` (AI 슬롭 7대 금지), `.claude/commands/harness.md`, and `scripts/execute.py` (claude -p 서브프로세스 격리 오케스트레이터).
  - **Interactive Deliverables:**
    - Full clean transcript with 1,506 timestamped cues mapped across all 25 chapters.
    - 5 official prompts extracted into `prompts/prompt_01~05.txt`.
    - 10-slide interactive dark-theme deck (`slides/index.html`) & single-page dashboard report (`lecture_report.html`).
    - Python generator script `build_slides.py`.
  - **Domain Application:** Formulated HW register-map embedded C/C++ harness & 3GPP hierarchical spec strategy for Group Leader persona.
  - **Index & Hot Cache:** Re-indexed `_sources/` via `scripts/generate_index.py` (Study: 34 sources) and updated `hot.md`.

- [2026-10-25 23:45] CHORE: Wiki-Organize 3-Step Pipeline & GitHub Knowledge Archive Integration
  - **Step 1 (Ingest & Archive):**
    - Established persistent GitHub knowledge repository: `_raw/github_repo_knowledge.json` and [[references/github-repository-archive|GitHub Repository Knowledge Archive]].
    - Backfilled 8 curated open source tools across 4 core engineering domains from 13 past daily briefing notes.
    - Updated `projects/NewsSummarizer.md` with ministry repo filtering, dynamic RSS date discovery, and knowledge archive system.
  - **Step 2 (Generate-Index):** Ran `scripts/generate_index.py` across all 6 `_sources/` directories (Study: 33, News: 22, Projects: 12, Clippings: 3) and rebuilt `_sources/_index.md`.
  - **Step 3 (Wiki-Lint & Link):**
    - Verified all wikilinks, added [[github-repository-archive]] to `index.md` References.
    - Audited CI/CD workflow `.github/workflows/agent_tech_summarizer.yml` to preserve knowledge databases and markdown archives.
    - Synchronized master `index.md`, `log.md`, and `hot.md`.

- [2026-09-20 23:42] CHORE: Wiki-Organize 3-Step Pipeline Execution
  - **Step 1 (Ingest):** Audited prompt assets and latest study notes; verified concepts/entities mapping in `.manifest.json`.
  - **Step 2 (Generate-Index):** Ran `scripts/generate_index.py` across 6 `_sources/` directories (Study: 33, News: 21, Projects: 11, Clippings: 3) and rebuilt `_sources/_index.md`.
  - **Step 3 (Wiki-Lint & Link):** Audited vault-wide wikilinks; resolved broken references in Opic, Clang-CodeGraph, and Oh Gun-young notes; confirmed 100% schema & link health.
  - Synchronized master `index.md`, `log.md`, and `hot.md`.

- [2026-09-20 23:30] FEAT: Clang-CodeGraph Comprehensive Concept & Study Guide Expansion
  - Created concept note: [[concepts/clang-codegraph|Clang 코드그래프 (Clang CodeGraph)]] (AST, Call Graph, HW Register Map, Tree-sitter vs Clang comparison, Group 2nd Brain 4-step pipeline).
  - Expanded `_sources/Study/Codebase-Understanding/Clang-CodeGraph/20260920/Semantic_CodeGraph_Indexer_Clang.md` with full open source ecosystem (`clangd-graph-rag`, `CodeScope`, `codegraph`) and embedded graph schema.
  - Linked bidirectional relations across `concepts/semantic-codegraph-indexer.md`, `concepts/clang-codegraph.md`, and master `index.md`.
  - Updated `.manifest.json`, `log.md`, and `hot.md`.

- [2026-09-20 22:58] FEAT: Clang Semantic CodeGraph Indexer Study & Concept Integration
  - Established domain archive: `_sources/Study/Codebase-Understanding/Clang-CodeGraph/20260920/`.
  - Authored comprehensive study note: `Semantic_CodeGraph_Indexer_Clang.md` (AST, LibTooling, `compile_commands.json`, HW Register Map linking, Graph-RAG MCP pipeline).
  - Developed executable Python indexer script: `semantic_codegraph_indexer.py` (libclang AST traversal + fallback regex simulation, exports nodes & edges to JSON).
  - Created concept note: [[concepts/semantic-codegraph-indexer|시맨틱 코드그래프 인덱서 (Semantic CodeGraph Indexer)]].
  - Updated `_sources/` folder indexes via `scripts/generate_index.py` (Study: 33 sources registered).
  - Updated master `index.md`, `.manifest.json`, `log.md`, and `hot.md`.

- [2026-09-20 21:42] CHORE: Wiki-Organize Pipeline Execution (OPIc Study Ingestion)
  - Distilled `_sources/Study/Opic/클로이/20260920/오픽_건강_돌발주제_클로이.md`.
  - Created concepts: [[concepts/opic-mbc-framework|MBC 프레임워크 (MBC Speaking Framework)]], [[concepts/fact-and-feeling-technique|Fact + Feeling 기법 (Fact and Feeling Technique)]].
  - Created entity: [[entities/hackers-chloe|해커스 클로이 (Chloe)]].
  - Cross-linked to Opic study notes and verified bidirectional link graph.
  - Re-synchronized master `index.md`, `.manifest.json`, `log.md`, and `hot.md`.
- [2026-09-20 21:30] FEAT: OPIc Study Repository & Teacher Chloe Health Topic Archive
  - Established teacher/date archive architecture: `_sources/Study/Opic/클로이/20260920/`.
  - Moved and linked Hackers Chloe 7-month OPIc special lecture PDF handout.
  - Extracted 482-line clean YouTube subtitle transcript and 5 core lecture slide PNGs.
  - Created comprehensive study note `오픽_건강_돌발주제_클로이.md` (Question, MBC Framework, 10 body shape expressions, Fact+Feeling method, Model Answer script).
  - Built interactive dark-theme training dashboard `opic_study_dashboard.html` with TTS playback, 75s speech timer, and vocab flashcards.
  - Re-indexed `_sources/Study/_index.md` (30 sources) and updated top-level OPIc README.
- [2026-09-20 21:25] CHORE: Wiki-Organize Pipeline Execution (Study Finance Ingestion)
  - Ingested `_sources/Study/Finance/오건영/20260920/AI_혁명과_세계경제_오건영.md`.
  - Created concepts: [[concepts/yamani-paradox|야마니 패러독스 (Yamani Paradox)]], [[concepts/barbell-strategy|바벨 전략 (Barbell Strategy)]].
  - Created entity: [[entities/oh-gun-young|오건영 (Oh Gun-young)]].
  - Regenerated all `_sources/` folder indexes via `scripts/generate_index.py` (Study: 27 sources registered).
  - Executed wiki-lint & cross-linking: bidirectional links with `concepts/yield-curve-inversion`, `concepts/bond-laddering`, `concepts/vibe-coding`, and `concepts/NewsSummarizer-Architecture`.
  - Updated master `index.md`, `.manifest.json`, `log.md`, and `hot.md`.
- [2026-09-13 16:36] generate-index folders=Books,Clippings,News,Projects,Study,Work-Ideas files=49
- [2026-09-13 16:34] CHORE: Wiki-Organize Pipeline Execution
  - Ingested 5 sources into concepts (embedded-software, yield-curve-inversion, bond-laddering) and entities (news-summarizer, fable-5-1, gpt-6-astra).
  - Moved processed raw drafts to _raw/_archived/
  - Rebuilt all `_sources/` master indexes via `generate_index.py`.
  - Validated and updated master `index.md`, `log.md`, `hot.md`, and `.manifest.json`.
- [2026-09-10 23:03] FIX: Google Sheets Subscriber Synchronization & Secret Update (NewsSummarizer)

  - Issue: Scheduled agent ran and sent emails only to primary receiver (총 1명 발송 완료), missing 7 Google Form response subscribers.

  - Root Cause: GitHub Secret `SUBSCRIBERS_CSV_URL` was registered on Aug 21 with `/pub?output=csv` pointing to empty default sheet (`gid=652869560`). Code also only triggered multi-sheet discovery if URL explicitly contained `pubhtml`.

  - Fix: Upgraded `get_additional_subscribers()` in `tech/main.py` and `finance/main.py` to automatically detect any Google Sheets URL format, discover all tab `gid`s via `pubhtml`, and extract subscribers with `User-Agent` headers.

  - Secret Updated: Updated GitHub Secret `SUBSCRIBERS_CSV_URL` via `gh secret set`.

  - Verification: Added subscriber verification step to `verify_all.py` (7/7 checks pass) and unit tests in pytest (23/23 pass). Pushed to `main` and verified GitHub Actions CI pass.

- [2026-09-06 23:15] CHORE: Wiki-Organize Pipeline Execution (Study Notes Ingestion)

  - Extracted concepts & entities from `OpenHuman_심층분석_및_사내_Group_2nd_Brain_연계.md`.

  - Created `concepts/memory-tree.md` and `entities/tokenjuice.md`.

  - Rebuilt all `_sources/` master indexes via `generate_index.py`.

  - Validated and updated master `index.md` alphabetically.

- [2026-09-06 15:48] FEAT: Telecom & Mobility Strategy C-Pilot (통신·모빌리티 전략 분석기)

  - Persona & Role: C-Level Strategy Advisor (수익 모델/BM 다각화, TCO 절감, SWOT 위협/기회 분석).

  - Monitoring Target: Broadcom, Marvell, Qualcomm, MediaTek, NXP (Custom SoC/ASIC), Fibocom, Quectel (CPE/FWA), Starlink (Direct-to-Cell NTN), Telco.

  - Standard Format: Executive Summary (3줄), Business Impact, 벤더 다각화 매트릭스 표, 후속 질문 2~3개.

  - Markdown Table Parser: 이메일 클라이언트 인라인 스타일 <table> 및 모바일 가로스크롤 반응형 변환 엔진 탑재.

  - Test & Live Run: Pytest 12/12 All Pass, verify_all 6/6 All Pass, 2026-09-06_News_Briefing.md 생성 및 이메일 발송 완료.

- [2026-09-06 15:30] FEAT: Senior Mentor Developer GitHub Trend Curation (4-Category Balanced Selection)

  - Role & Persona: 20년 차 시니어 개발자(멘토) 관점의 담백하고 실용적인 톤앤매너 도입.

  - 4 Categories: Second-Brain, Code Review AI, Codebase understanding, Embedded SW implementation.

  - Balanced Selection: 스테디셀러(Star 다수 / All-time Classic) 1개 + 신흥 루키(Trending) 1개 조합 추천 (Overview + Senior's Insight).

  - Robust Ingestion & Fallback: Awesome-list/스팸 필터링 및 4대 카테고리 실존 오픈소스 Fallback(logseq, openhuman, pr-agent, code-review-graph, ast-grep, codebase-memory-mcp, FreeRTOS, embassy-rs) 구축.

  - Email & UI: 모던 인라인 CSS 뱃지(💡 Senior's Insight, 🎯 Overview) 및 카테고리 컬러 카드 도입.

  - Tests: Passed 10/10 pytest and 6/6 automated verify_all checks.

- [2026-09-06 00:53] FEAT: Automated Integrated Verification Pipeline (verify_all & CI)

  - Engine: Built `verify_all.py` with 6 automated checks (Config, RSS, GitHub API, HTML Render, Email Dispatch, Pytest).

  - Tests: Created `tests/test_email.py` (5 tests covering multipart MIME, HTML generation, and SMTP errors). Total 10/10 tests passing.

  - GitHub Actions: Updated `sys_news_summarizer_ci.yml` and `tmpl_python_ci.yml` with `workflow_dispatch` and Step Summary Markdown reporting.

- [2026-09-06 00:48] UPDATE: Add Global Big Tech & AI Frontier M&A to Daily News Summarizer

  - Config: Added `Global Big Tech & AI Frontier: M&A, Strategy & Capital Flow` to `config.json` tracking OpenAI, Anthropic, xAI, Databricks, CoreWeave, and hyperscaler deals.

  - Prompts: Updated `_build_executive_prompt` in `main.py` with the 3rd lens (Big Tech & AI Frontier strategic moves, compute alliances, ecosystem lock-in).

  - Documentation: Updated [[projects/NewsSummarizer]], `hot.md`. Verified all unit tests pass.

- [2026-09-06 00:05] UPDATE: Daily News Summarizer 3-Section & HTML Email Overhaul

  - Config: Restructured `config.json` around Group 2nd Brain, Codebase Loop & Review, AI Hardware, and Mobile Mobility + GitHub Trend queries.

  - Core Logic: Added `fetch_github_trending`, `analyze_github_trending`, `generate_executive_summary`, and `generate_html_email` in `main.py`.

  - Multi-LLM & Fallback: Maintained Gemini-3.1-flash-lite & OpenAI GPT-4o-mini dual engine.

  - HTML Email: High-aesthetic responsive newsletter layout with inlined CSS for universal mail client support.

  - Testing & Docs: Passed 5/5 pytest suite, updated `README.md`, [[projects/NewsSummarizer]], and `hot.md`.

- [2026-09-05 23:46] ORGANIZE: OpenHuman Enterprise 2nd Brain Integration

  - Source created: [[_sources/Study/AI-Lectures/편한AI/20260905/OpenHuman_심층분석_및_사내_Group_2nd_Brain_연계|OpenHuman 심층 분석 및 사내 Group 2nd Brain 연계 구축 전략]].

  - Concept updated: [[concepts/2nd-brain-system-design-blueprint]] (Phase 1 Ingestion 레이어에 OpenHuman 패턴 & Revisit 체크리스트 반영).

  - Journal updated: [[journal/2026-09-05]] (사내 구축 전략 연계 링크 추가).

  - Generate-Index: Re-synchronized `_sources/` folder indexes (Study 폴더 20개 파일 등록).

  - Wiki-Lint: 82개 지식 문서 전수 검사, 0개 orphan 페이지, 100% 링크 건전성 유지.

  - Tracking: log.md, hot.md, .manifest.json 갱신.

- [2026-09-05 23:21] ORGANIZE: Full 3-step wiki-organize pipeline execution

  - Ingest: Processed 20260905 GitHub trend note (_sources/Study/AI-Lectures/편한AI/20260905/github-trend-2026-09-05.md).

  - Entities created: [[entities/openhuman]], [[entities/firefly-iii]], [[entities/ecc]].

  - Synthesis created: [[synthesis/ai-trends-2026-09-05]].

  - Concepts updated: [[concepts/active-second-brain]], [[concepts/harness-engineering]].

  - Journal updated: [[journal/2026-09-05]].

  - Generate-Index: Re-synchronized all _sources/ folder indexes (34 files across 8 folders).

  - Wiki-Lint & Link: Full audit of 82 knowledge pages. 0 orphan pages, 100% schema compliance.

  - Master Index: Synchronized index.md, log.md, hot.md, and .manifest.json.

- [2026-09-05 23:18] CREATE & LINK: OpenHuman & Firefly III Integration

  - Created entities: [[entities/openhuman]], [[entities/firefly-iii]].

  - Updated concept: [[concepts/active-second-brain]] (linked workspace data & financial ledger layers).

  - Updated journal: [[journal/2026-09-05]] (recorded architectural insights and 4 reference links).

  - Synchronized: index.md, log.md, hot.md.

- [2026-09-04 02:20] ORGANIZE: Routine wiki-organize execution

  - Ingest: Verified _raw/ staging (clean) and .manifest.json (21 sources tracked).

  - Generate-Index: Re-synchronized all _sources/ folder indexes (34 files across 8 folders).

  - Wiki-Lint & Link: Full audit of 72 knowledge pages. 0 broken links, 0 orphans, 100% schema compliance.

  - Master Index: Synchronized index.md, log.md, and hot.md.

- [2026-09-04 02:00] ORGANIZE: Executed full 3-step wiki-organize pipeline

  - Ingest: Processed CodeMate clipping, 2026-09-01 Slide Video Workflow, and 2026-09-01 News Briefing.

  - Entities created: [[entities/codemate]], [[entities/unitree]], [[entities/notebooklm]], [[entities/google-vids]].

  - Concepts created: [[concepts/slide-video-workflow]].

  - Generate-Index: Rebuilt _sources/ folder indexes (34 files across 8 folders).

  - Wiki-Lint: 70 knowledge pages audited. 0 broken links, 0 orphans, 100% schema compliance.

  - Manifest & Index: Synchronized .manifest.json, index.md, log.md, and hot.md.

- [2026-08-02 20:05] INIT vault_path="c:\Users\kihok\내 드라이브\MyWiki" categories=concepts,entities,skills,references,synthesis,journal,projects

- [2026-08-09 18:14] INGEST https://www.youtube.com/watch?v=GrEFRTmbMfI -> concepts/llm-wiki-vs-rag.md

- [2026-08-09 18:33] CREATE references/AI-Tools/ai-agent-skills-catalog.md

- [2026-08-09 18:38] INGEST _source/Study/AI-활용법/LLM_WiKi/LLM Wiki 설치 사이트.md -> weknora.md, xwiki.md, obsidian-llm-plugins.md, llm-wiki-tools-comparison.md

- [2026-08-09 23:56] INGEST https://github.com/jha0313/skills_repo -> ai-readiness-cartography.md, improve-token-efficiency.md, presentation-slides-generator.md

- [2026-08-10 00:26] INGEST _source/Projects/HW Change List E2E implementation loop/handoff.md pages_updated=0 pages_created=6 mode=append

- [2026-08-16 02:24] INGEST _source/Study/AI-Lectures/커리어해커알렉스/20260816_진짜AX/20260816_진짜AX_학습메모.md -> ax.md, human-on-the-loop.md, harness-engineering.md, career-hacker-alex.md

- [2026-08-16 11:51] GRAPH_COLORIZE mode=by-tag groups=10 backup=graph.json.backup-20260816-1151



- [2026-08-16 11:56] WIKI_NARRATE topic=\



L�	���X�



$Ƙ�



youtube



���\ voice=lecturer result_pages=4 mode=normal saved=false outcome=success





- [2026-08-16 16:50] INGEST _source/Study/AI-Lectures/실밸개발자/20260816/AI_시대에_상위_1퍼센트가_되는_법.md pages_updated=1 pages_created=2 mode=append

- [2026-08-16 22:49] INGEST agent:research-agent 2nd Brain Architecture Plan (2026-08-16) -> agentic-vault.md, stateless-orientation.md



- [2026-08-17 13:25] INGEST _source/Study/AI-Lectures/편한AI/20260817/obsidian_llm_wiki_guide.md -> llm-wiki-workflow.md, generate-index.md, action-oriented-ai.md, ai-agent-reporting.md



- [2026-08-17 22:39] LINT issues_found=3487 orphans=368 broken_links=1324 missing_summary=374



- [2026-08-17 22:56] LINT_CONSOLIDATE links_fixed=3 orphans_rescued=0 lifecycle_updates=0 tier_demotions=0 tag_fixes=0 contradiction_callouts=0 report=synthesis/consolidation-2026-08-17.md



- [2026-08-17 23:19] INGEST _sources/Study/AI-Lectures/편한AI/20260817/Agentic_2nd_Brain_Architecture.md -> active-second-brain.md, wiki-layer-architecture.md



- [2026-08-17 23:19] INGEST _sources/Study/AI-Lectures/편한AI/20260817/big_tech_ai_workflow_proposal.md -> agentic-scaffolding.md, multi-agent-code-review.md, issueops.md, vibe-coding.md



- [2026-08-17 23:19] INGEST _sources/Study/AI-Lectures/편한AI/20260817/lecture_slides.md -> active-knowledge-pipeline.md, cognitive-overload.md



- [2026-08-17 23:21] generate-index folders=00_Inbox,90_MOC,Books,Clippings,News,Projects,Study,Work-Ideas files=16



- [2026-08-17 23:24] DIGEST period="1d" new_pages=8 updated_pages=0 themes=5 connections=0 saved=true



- [2026-08-23 21:13:21] generate-index  folders=00_Inbox, 90_MOC, Books, Clippings, News, Projects, Study, Work-Ideas  files=18



- [2026-08-23 21:22:38] LINT issues_found=97 orphans=5 broken_links=30 stale=0 contradictions=0 prov_issues=0 missing_summary=40 fragmented_clusters=0 visibility_issues=0 promotion_candidates=0 synthesis_gaps=0 relationship_issues=0







- **2026-08-23**: Ingested `_sources/News/Daily_Summaries/2026-08-23_News_Briefing.md` via `wiki-ingest`. Extracted 6 pages (AI-Native RAN, Physical AI, Agentic Workflow, etc.).



- [2026-09-01] INGEST source='2026-08-29~31_News_Briefing' pages_updated=4 pages_created=8 mode=append



- [2026-09-01] LINT: Completed wiki vault health audit. 52 wiki pages, 40 sources. Auto-repaired 15 syntax formatting issues. Graph integrity verified.



- [2026-09-01] generate-index folders=00_Inbox,90_MOC,Books,Clippings,News,Projects,Study,Work-Ideas files=31



- [2026-09-01] INGEST source=_sources/Study/AI-Lectures/편한AI/20260901/Research_report_LLM_2nd_Brain_Seoul (1).md created=5 (graph-rag, agentic-rag, memgpt, mcp-server, multi-tier-knowledge-architecture) updated=2 (active-second-brain, llm-wiki-vs-rag)- [2026-09-03] INGEST source=_sources/Study/AI-Lectures/편한AI/20260903/ created=7 (context-compression, moe-streaming, headroom, slotstream, smolcoder, rhema, neo4j) updated=1 (graph-rag)

- [2026-09-03 15:39] generate-index folders=00_Inbox,90_MOC,Books,Clippings,News,Projects,Study,Work-Ideas files=34

- [2026-09-03 15:41] LINT: Completed wiki vault health audit. 63 wiki pages in scope. 0 broken links. 0 frontmatter issues. Graph integrity verified.

- [2026-09-14 01:03] generate-index folders=Books,Clippings,News,Projects,Study,Work-Ideas files=60
- [2026-09-14 01:03] LINT: Completed wiki vault health audit. Graph integrity verified, no broken links found.
- [2026-11-01T01:38:00+09:00] wiki-organize: ingested AI Code Review lecture & PHY SW Deep Research -> created 3 concepts (phy-embedded-code-review, isr-concurrency-verification, hybrid-rule-agent-review), 3 entities (open-code-review, opencode, farol), 1 synthesis (phy-sw-ai-code-review-strategy); synced _sources/_index.md (Study: 47 files).
