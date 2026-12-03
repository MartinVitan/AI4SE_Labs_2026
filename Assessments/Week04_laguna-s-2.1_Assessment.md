# Assessment by laguna-s-2.1

## Week 04 Requirements — Task 1
- Awarded: 4.64b out of 5b
- Commentary: The network is implemented as a 6-script pipeline (load, candidates, zjednot, over, oprav, final) that reads a corpus from an input directory, elicits requirement candidates with LLMs, merges and reviews them, and writes a single structured JSON document. ANS1-ANS5 are all clearly met: there are five LLM-invoking nodes, a deterministic load node, three distinct models (gpt-6-luna, gpt-5.6-luna, gpt-5.4-nano), and a true LangGraph feedback loop between the review and repair nodes with a maximum iteration cap. OS1-OS8 are met: the output is one structured document with unique IDs, full source tracing, names plus paragraph explanations, priorities backed by an explained scale, and normalized language. OS9 is not met because the blacklist is hard-coded to an empty list in final.py with no mechanism to record discarded/conflicting/nonsensical requirements. 8 of 9 OS requirements met; 5 of 5 ANS requirements met.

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
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | No | 0 | |

### Evidence for each met requirement

- **ANS1** - `candidates.py:21` (`choose_cand` calls `a.chat.completions.create`), `zjednot.py:33` (`zjednot_davku_kandidatov` calls `a.chat.completions.create`), `over.py:35` (`review` calls `a.chat.completions.create`), `oprav.py:166` (`repair_batch` calls `a.chat.completions.create`), `final.py:33` (`prepare_batch` calls `client.chat.completions.create`) — five distinct LLM-invoking functions, exceeding the minimum of 3.
- **ANS2** - `load.py:4-52` (`find_files`, `load_file`, `compare_with_inputSources_table`) — pure file-system/string logic with no API/LLM call; the deterministic first step of the pipeline.
- **ANS3** - `oprav.py:263-277` (`c_graph`) plus conditional edge at `oprav.py:270-275` — LangGraph `StateGraph` with nodes `rep` (repair), `rew` (review), `final`; the conditional edge from `rew` loops back to `rep` when `repair_r < 2` and issues/missing IDs remain, capped at 2 iterations — an explicit feedback loop between review and repair.
- **ANS4** - `candidates.py:7` (`m = "gpt-6-luna"`), `zjednot.py:6` and `oprav.py:8` and `final.py:5` (`m = "gpt-5.6-luna"`), `over.py:6` (`m = "gpt-5.4-nano"`) — three distinct model identifiers actually selected as the `model` argument in API calls.
- **ANS5** - `oprav.py:4` (`from langgraph.graph import END, START, MessagesState, StateGraph`), `oprav.py:264` (`graph = StateGraph(MessagesState)`), `oprav.py:265-276` (`add_node`/`add_edge`/`add_conditional_edges`/`compile`) — the network is implemented with the LangGraph framework.
- **OS1** - `final.py:109-126` (document dict with `title`, `priority_scale`, `requirements`, `proposals`, `open_questions`, `other_items`, `blacklist`, `unresolved_review_issues`) written as one JSON file `final_requirements.json` — a single structured document.
- **OS2** - `final.py:61` (`"id": normalized_id`) and `final.py:145-148` mapping `normalized_id` per candidate; every requirement item in `final_requirements.json` carries a unique `id` (N001, N002, N013, ...).
- **OS3** - `zjednot.py:8-36` (`zjednot_davku_kandidatov` groups candidates describing the same need), `zjednot.py:52-76` (re-runs merging across batches and tracks `used_ids` so each candidate is merged at most once) — semantic de-duplication is performed before output.
- **OS4** - `final.py:66-68` (`candidate_ids`), `final.py:48-59` (`source_documents`/source_path collected from evidence), `final.py:67` (`evidence` array kept) — each output requirement carries its source candidate IDs, source document paths, and evidence quotes.
- **OS5** - `final.py:25-28` (prompt requires `"name"` and a paragraph `"explanation"`), `final.py:62-63` (`name` and `explanation` fields) — every requirement has a short descriptive name and a paragraph-long explanation (e.g. N001 name "Report aktuálneho počtu položiek", ~3-sentence explanation).
- **OS6** - `final.py:64` (`priority` per item) and `final.py:111-116` (`priority_scale` explaining HIGH/MEDIUM/LOW/UNASSIGNED, with UNASSIGNED reserved for open questions) — each requirement is assigned a priority and the scale is documented in the same document.
- **OS7** - `zjednot.py:16-32` (prompt instructs unified language and preserving differences), `over.py:13-24` (review prompt explicitly checks for possible conflicts/contradictions between merged items) — consistency normalization and conflict detection are built into the pipeline.
- **OS8** - `load.py:5-11` (`find_files` discovers every `.txt`/`.eml` under the corpus without hard-coding paths) and `inputSources.txt:1-20` (20 source documents) — candidates are elicited from all loaded sources; the output `final_requirements.json` contains requirements traced to every source (e.g. conversations, meetings, early_draft_srs_galecia, survey_results_2009, interviews, emails, reference text).
