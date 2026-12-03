# Assessment by mimo-2.6-flash

## Week 04 Requirements — Task 1
- Awarded: 4.64b out of 5b
- Commentary: The submission implements a six-stage pipeline (load -> candidate extraction -> unification -> review -> LangGraph repair loop -> final document) over a 15-file corpus, eliciting 449 candidates and producing a 350-item structured document with unique IDs, priorities, tracing and full-text evidence. All 5 ANS requirements and 8 of 9 OS requirements are met, with a genuine StateGraph feedback loop (capped at 2 iterations) and three distinct LLM models as notable strengths. The only unmet spec is OS9: the blacklist section exists in the output but is hard-coded empty in final.py and no agent, prompt or code path ever records discarded requirements there. Minor robustness weaknesses (malformed issue objects mixed into `unresolved_issues`, possible KeyError on hallucinated `normalized_id` in `rep`) do not affect spec compliance.

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | No | 0 | The output document contains a `blacklist` section, but it is a hard-coded empty literal (`final.py:121`) and no code path, prompt or agent ever populates it. The review step (`over.py`) detects `possible_conflict`/`bad_merge` issues, yet conflicting items stay in the document and are only copied to `unresolved_review_issues`; nothing is ever formally discarded with a recorded reason, so no network element addresses the blacklist spec. |

### Evidence for each met requirement

<!-- For every met requirement, provide:
     **ANSx / OSx** - <file:line> — <symbol/function/field/prompt-line> — <one sentence explaining why this satisfies the requirement>
     Leave COMMENTARY blank in the table for met rows; only fill COMMENTARY for rows that are NOT met.
-->

- **ANS1** - `candidates.py:9-28` — `choose_cand()` calls `a.chat.completions.create(model="gpt-6-luna", ...)` — first LLM-invoking node extracting candidate requirements from a document.
- **ANS1** - `zjednot.py:8-36` — `zjednot_davku_kandidatov()` invokes `gpt-5.6-luna` — second LLM node unifying candidate batches.
- **ANS1** - `over.py:10-38` — `review()` invokes `gpt-5.4-nano` — third LLM node reviewing merged candidates (additional LLM nodes exist in `oprav.py:133-174` `repair_batch()` and `final.py:8-69` `prepare_batch()`).
- **ANS2** - `load.py:4-11` — `find_files()` — pure deterministic file discovery (`.txt`/`.eml` under the input directory), plus deterministic ID assignment in `candidates.py:25-27` and deterministic file writing in `oprav.py:246-261` (`final()` node).
- **ANS3** - `oprav.py:263-277` — `c_graph()` adds nodes `rep` -> `rew` and a conditional edge returning to `"rep"` while `repair_r < 2` and issues/missing IDs remain — a LangGraph feedback loop where the reviewer re-checks the repaired output, iteration-capped.
- **ANS4** - `candidates.py:7` (`m = "gpt-6-luna"`), `zjednot.py:6` (`m = "gpt-5.6-luna"`), `over.py:6` (`m = "gpt-5.4-nano"`) — three distinct LLM models used across nodes.
- **ANS5** - `oprav.py:4` (`from langgraph.graph import END, START, MessagesState, StateGraph`), `oprav.py:263-277` (`StateGraph` with `add_node`, `add_edge`, `add_conditional_edges`, `compile()`), `oprav.py:310-314` (`app.invoke(...)`) — the network's repair/review stage is implemented and executed as a compiled LangGraph graph.
- **OS1** - `final_requirements.json:1-7922` — single JSON document with `title`, `priority_scale`, `requirements`, `proposals`, `open_questions`, `other_items`, `blacklist`, `unresolved_review_issues` — all output collected into one structured document (built at `final.py:109-126`).
- **OS2** - `zjednot.py:57-68` — `candidate["normalized_id"] = "N" + str(n).zfill(3)` — programmatic unique ID per unified item; `candidates.py:25-26` assigns `document["ID"] + "::C" + n` per candidate; final output has 350 items with unique IDs (337 `N###` IDs plus 13 recovered `path::C#` IDs, e.g. `final_requirements.json:4766`).
- **OS3** - `zjednot.py:16-21` — prompt: "Zoskup kandidátov, ktorí popisujú tú istú potrebu a majú rovnaký význam... Podobnosť tém... nie je postačujúca" — dedicated unification agent groups semantically identical candidates (e.g. `final_requirements.json:131-155` N015 merges C1+C2), and `over.py:16` explicitly hunts for "zjednotenie kandidátov, ktorí nemajú rovnaký význam" (bad merges).
- **OS4** - `final.py:60-68` — every item carries `candidate_ids`, `source_documents` and `evidence` (with `source_path` per quote), traced back in `zjednot.py:63-70` from original candidates — e.g. N001 lists `conversations/conv_pines014_material_volume.eml` and its verbatim quote (`final_requirements.json:19-27`).
- **OS5** - `final.py:17-19` — prompt requires "krátky výstižný názov a vysvetlenie v jednom odseku približne 2 až 4 vety"; output items contain `name` and paragraph `explanation` fields (e.g. `final_requirements.json:12-13`).
- **OS6** - `final.py:19-23` — prompt defines HIGH/MEDIUM/LOW/UNASSIGNED priority rules; `final.py:111-116` — `priority_scale` object explains every level in the output document (`final_requirements.json:3-8`), and each item has a `priority` field.
- **OS7** - `zjednot.py:16-18` — unification prompt enforces one shared formulation with preserved kinds; `over.py:16-18` — reviewer explicitly looks for "možné rozpory medzi zjednotenými položkami"; output is uniformly Slovak with a consistent `requirement/proposal/open_question` taxonomy and consistent field vocabulary.
- **OS8** - `zjednot.py:71-77` — `missing_candidates` computed as `set(original_by_id) - used_ids`; `over.py:76-79` — missing candidates are themselves sent to the reviewer; `oprav.py:53-77` — `back_missing()` restores them (13 restored, visible as `path::C#` IDs in the final document) and `oprav.py:270-275` refuses to finish while missing IDs remain; `oprava_report.json:3` — `remaining_missing_candidate_ids: []` proves full coverage of all 449 elicited candidates; `load.py:26-52` additionally cross-checks loaded files against `inputSources.txt`.
