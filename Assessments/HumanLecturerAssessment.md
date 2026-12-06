# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: You used the frameworks extensively (by adding custom items to prompts and generating few-shot examples), that is very nice - a prompting framework will often be just a starting point, that you iteratively adjust to your specific needs, so I realy appreciate this

## Task 2
- Awarded: 1b
- Commentary: Comparison is nice, I appreciate the graphs; it would be nice to see violin plots of prediction times - that is way more informative than just bar graph of medians/averages - look them up; also we can see here that more sophisticated prompt does not always yield the best results - some collegues achieved nearly 100% accuracy with GPT-5.6-Luna model with strict framework-following prompts as opposed to your ~30% accuracy - that is absolutely allright for this lab, and there are also more factors (prompt wording, coding assistant, ...), your takeaway should be that in your real efforts, you can start with simple prompt, and only make it more sophisticated if you need better results (and you'll eventually develop instinct for this) 

## Task 3
- Awarded: 1b
- Commentary: Jaccard is pretty unexpected for me I like it (I know it as semantic textual similarity method, usually); it would be nice to see violin plots of Jaccard values as well; it would be also nice to see a case where the accuracy and Jaccard would be significantly different (even if just a hypothetical one)

## Task 4
- Awarded: 2b
- Commentary: I like the boxplots, they are almost as informative as violin plots; you pretty deep dived with the statistical tests; I also appreciate the limitations section at the end

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: good that you restric feedback loop iterations; one source file per agent is a great way to keep your code organized; good priority scale - kind of standard I have seen in the industry; tests are a nice touch
- Breakdown:

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.40 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.40 | |
| ANS3. At least 1 feedback loop | Yes | 0.40 | |
| ANS4. At least 3 different LLM models | Yes | 0.40 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.40 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |

# Week 05 Designing
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: you traveled far and wide within the architecture proposals - the 'follow-ups' nicely show some deep diving, were you not lost at some point? :)

## Task 2
- Awarded: 1.5b
- Commentary: I second the final decision; I appreciate the risks section in ADR; I'm thinking that maybe background worker and load balancer are maybe a bit premature details at this stage of design, but since the situation we are modelling was not clearly defined, it may make sense

## Task 3
- Awarded: 2b
- Commentary: cool that you split the required skill into two - sometimes you may want to create ADR e.g. from input files rather than by discussing it; great that your skills also feature additional files; the skill could enable greater technical debt if it was refined to do so, but I appreciate the honesty; in general, skills SHOULD lead to time saving, as they spare you the need to write detailed prompts, of course, not every skill on every occassion actually ends up serving this cause; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on