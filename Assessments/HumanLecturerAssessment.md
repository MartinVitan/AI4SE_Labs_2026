# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: interesting to try prompting in Slovak; okay choice of frameworks; look up also ones that work a bit differently, e.g. CoT, think tags, ToT, few-shot

## Task 2
- Awarded: 1b
- Commentary: careful about RACE, it failed at identifying unsolvable task (line 67);report is okay; appreciate vector format of the diagram; violin plot of inference times would have been nice

## Task 3
- Awarded: 1b
- Commentary: F1 is nice choice for balancing classification/retrieval tasks

## Task 4
- Awarded: 2b
- Commentary: report is okay, usage of statistical tests; also look up parametrical tests, they may be applicable

# Week 04 Requirements
- Awarded: 4.67b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 4.67b
- Commentary: I appreciate that you split code into separate files; also cool that you save JSON files with results of individual steps; but .py and .JSON files should have their own folders; list of input documents should not be hand-made by the user, it should be created by the network (that would only require a path to the root folder on input); JSON as an output file is a bit too structured, but it's okay and the upside is easier automated validation and analysis; extra features of the output document that I appreciate - requirement/proposal distinction, full-text evidence, open questions, review issues; note that you could have implemented the whole pipeline as LangGraph nodes, however I appreciate the "1 step - 1 script, communicate via files" architecture, I use it myself quite a lot; hierarchical batch merging is a cool idea; good that you restrict iteration caps; slovak in function naming is a bit unusual - not that downside is that you will cause trouble if a non-Slovak speaker should ever continue in your project; I think your setup might fail with hallucinated IDs during revision, raising KeyError?; hard-coded blacklist in final.py cannot cound as valid OS9
- Breakdown:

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
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | No | 0 | hard-coded to be empty |

# Week 05 Designing
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: you validated and tried to understand the architectures via concrete examples of workflows without driving in full width details across all use cases, I consider that a good approach

## Task 2
- Awarded: 1.5b
- Commentary: nice reiterations on the ADR; I'd like to highlight the strive toward de-duplication of information

## Task 3
- Awarded: 2b
- Commentary: in comparison, you attribute great weight to the depth of discussion - I'd say that the skill-enabled version does not inhibit discussion - it just can more naturally take place after the ADR is created rather than before it; overall, the point of skill is to repeat the workflow/session you have created by solving some problem with much less typing and less interaction from the user; of course, if your primary interest is to discuss, there won't really be less interactions - in this particular use case, you just spend less effort obtaining an ADR; the shortcomings such as less depth can be mitigated by refining the skill; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on

# Week 06 Implementation
- Awarded: 3.75b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0.5b
- Commentary: CLI commands are the most reasonable option here, so nice; nice touch about .git cleanup

## Task 2
- Awarded: 0.25b
- Commentary: line-based chunking would be better with partial chunk overlap, to try to avoid losing context-based information for border lines; for source codes, AST-aware chunking would have been even better; good that you enable processing even non-code files and skip build artifacts and 'meta' folders

## Task 3
- Awarded: 1.5b
- Commentary: great that you employ an embedder model (and raise concern about TF-IDF); for storage, a vector database would have been more interesting over plain JSON(L)

## Task 4
- Awarded: 0.5b
- Commentary: since your vectors are already normalized, I believe that dot product and cosine similarity are equivalent; cosine for vector similarity is the default, but usually also the best, so nice; I appreciate the mention of Euclidean (which is equivalent to Minkowski when r=2)

## Task 5
- Awarded: 1b
- Commentary: nice that you dealt with the expired key - I would provide a new one if requested; this at least forced you to pay extra attention to individual test cases, which is not bad; in the end all passed, which is nice to see

## Bonus 1
- Awarded: 0b
- Commentary: nothing submitted

# Week 08 Dissecting
- Awarded: 5b out of 5b
- Commentary: task 2 - note that the deprecated functionality with 'prompts' folder should still work, but right, skills can be invoked as slash commands here and it is the up-to-date way to do it; task 8 - in your harness, both system prompt edit and rule alternatives are basically the same thing

## Task 1 - System prompt
- Awarded: 0.5b

## Task 2 - Slash command
- Awarded: 0.5b

## Task 3 - AGENTS.md
- Awarded: 0.5b

## Task 4 - Profile / mode
- Awarded: 0.5b

## Task 5 - Skill
- Awarded: 0.5b

## Task 6 - Subagents
- Awarded: 0.5b

## Task 7 - MCP tools
- Awarded: 0.5b

## Task 8 - Rules
- Awarded: 0.5b

## Task 9 - Stored configuration
- Awarded: 1b

## Task 10 - Bonus: typical LLM workflow
- Awarded: 0b

# Week 09 Large Repository
- Awarded: 5b out of 5b
- Commentary: nice that your ratings also feature explanations; cool that rude worked better - now we'd need to compare polite vs. rude feedback to learn whether it was the rudness that actually contributed to better answer; nice that agents.md helped, and apparently, grep-based search is not that good for this task with your setup; it would help to also analyse the associated costs to determine what might work well in your setup; the rude mostly helps when your agent jams and refuses to respect some rules or constraints (recently, mine refused to stop trying to access external directories despite repeated instructions not to until I wrote 'F*ck!!!'); the experiment's size/relevance is limited, the assignment was trying to be mindful of your tokens, hopefully you will keep these approaches in mind in future

## Task 1 - Basic
- Awarded: 1b

## Task 2 - Rude
- Awarded: 1b

## Task 3 - Hierarchic Agents.md
- Awarded: 1b

## Task 4 - Hierarchic Agents.md + Grep
- Awarded: 1b

## Task 5 - Comparison
- Awarded: 1b