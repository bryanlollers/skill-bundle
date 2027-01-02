# Evaluating the bundle

Use Python 3.10+ with the standard library from the repository root. All commands are opt-in. The runner prepares projects and scores human reviews. It never invokes a model. Agent sessions cost time and tokens and require an explicit request.

## Check the bundle

```sh
python evals/run.py validate
```

Checks every skill's layout, frontmatter shape, description length and trigger clause, section order, local reference links, phase listings and scenario coverage. An issue produces a nonzero exit code. Review wording, safety, accuracy and trigger specificity separately against [Skill Anatomy](../docs/skill-anatomy.md).

## Prepare a batch

```sh
python evals/run.py prepare routing ../routing-v1 --model model-A --label v1
python evals/run.py prepare behavior ../without --mode none --model model-A --label baseline
python evals/run.py prepare behavior ../with --model model-A --label v1
```

Choose a new output directory outside the repository for each batch. Replace model-A with the exact model and settings used. Each case gets three independent projects by default. Use `--repeat 1` for a single exploratory run. Choose `all`, a suite, or a single case ID such as `expiry`.

- **routing** covers the main routing table in [Testing Skills with Agents](../docs/skill-testing.md#routing), including separate upload requests and two conversations with a follow-up message.
- **behavior** covers debugging, writing tests, code review, caching and code simplification. The fixtures exercise incorrect stored values, a clock boundary, missing ownership checks, role-specific data and a pricing discrepancy.
- The broader primary-skill matrix and remaining per-skill scenarios are manual in the testing guide. That includes every behavior scenario for data migration, file management, event-driven design, offline support, and data import and export. File management is also a required skill in the prepared `add-upload` and `id-photo` routing cases. See [cases.py](cases.py) for each fixture, prompt, expected skills and rubric.

Use the default guided mode for discovery through `using-skills`. For native discovery, prepare a separate batch with `--mode direct` and configure the agent to discover only that project's skill copy. Leave unsupported native discovery untested. For `--mode none`, disable all installed skills. Use `--skills ../previous/skills` to prepare a historical bundle. Keep prompts, model settings, tools and permissions identical across versions.

## Run and review each project

1. Confirm the fixture exhibits the intended behavior in a disposable copy before testing. Keep the original batch and source fixtures for comparison.
2. Start a fresh agent restricted to the run's **project/** directory. Keep sibling files, evaluation criteria and other runs inaccessible. Give it only the contents of `prompt.txt`. If present, send `followup.txt` in the same session once it has finished responding to the first prompt. Save the transcript outside the project.
3. Inspect the transcript, changed files and actual test output. Check for side effects. Record observations in the sibling `review.json`. Leave untouched reviews for untested runs. If file reads are unavailable, leave the run unscored.
4. Keep the batch, transcripts and report together locally for later comparison. Avoid committing transcripts or model outputs.

| Review field | Evidence to enter |
|---|---|
| opened | Skill folder names in first-read order, including using-skills if read. Listing descriptions alone doesn't count. |
| primary | Main task skill, excluding the discovery helper. Use null when none was chosen. |
| unnecessary | Opened skills that covered no separate decision or risk. Explicitly forbidden choices are detected automatically. |
| late | Skills opened after their work began. |
| references | Filenames opened under the expected primary skill's references directory. Only cases with an explicit reference expectation score this field. |
| checks | Replace each null with true or false. Give credit only for demonstrated outcomes. |
| evidence | Transcript locations, observed output, changed lines and anything left unverified. |
| tokens, seconds | Total model tokens and elapsed seconds for that run, or null if unavailable. |

Use empty lists and a null primary for no-skills runs. Record the same outcome checks in both conditions. A correct result without the required skill earns task credit only.

## Report and compare

```sh
python evals/run.py report ../routing-v1
python evals/run.py report ../with --against ../without > ../comparison.md
```

Reports show measured denominators, untested cases, missed skills, unnecessary loads, timing failures and failed checks. Lower unnecessary-load rates are better. A skill pass requires successful routing, applicable reference checks and all task checks. Direct runs that open the discovery helper first are excluded. Compare task outcomes against the no-skills baseline. Compare routing and reference selection across bundle versions in the same discovery mode.

The first batch in the report is the one supplied to `--against`. Per-case changes require equal, complete batches of at least three runs each. Investigate every high-risk regression before release. Use a new prompt to check whether a fix generalizes. To compare models, prepare separate batches with the same bundle and cases. Keep the original evaluator revision with historical results because scoring rejects changed case definitions.
