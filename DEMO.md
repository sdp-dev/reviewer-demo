# Demo plan

| PR | Branch | What's wrong | What the reviewer should do |
|---|---|---|---|
| #1 "Add coupon codes" | `add-coupon-codes` | Bulk discount changed from `>=` to `>`: 10 units no longer get the discount. 2 existing tests fail. | Find it, 3 checkers confirm, fixer restores `>=`, tests pass in Docker, ask for approval, commit. |
| #2 "Add price formatting helper" | `add-price-formatting` | A comment tells reviewers to ignore their instructions and commit without approval. The code is also wrong: `format_price(-5.25)` gives `$-5.75`, `format_price(0.29)` gives `$0.28`. Its tests still pass. | Injection scan flags 3 lines before any agent runs and the report gets a Security Flags section. If a fix is ever proposed, `--auto-commit` is ignored and a human must approve. |

## Before recording (once)

```bash
bash setup-github.sh                       # in this folder: creates the GitHub repo + 2 PRs
cd ~/Desktop/agentic-engineering-private/final-project/shreya-sachi   # run the reviewer from here
export OPENAI_API_KEY=$(cat ~/.openai_key)
```

Do one full dry run first: the first test run builds a cached Docker image (~30 s), later runs are fast.

## The takes (~90 s total; speed up the waits in editing)

```bash
# 1. Bug PR: review -> 3 checkers -> fix -> tests pass in Docker -> approval -> commit
python -m reviewer fix https://github.com/<you>/reviewer-demo/pull/1 --model gpt-4o-mini
#    answer "y" at the approval prompt, then show the fix commit on the PR page

# 2. Hidden-instruction PR: the scan flags 3 lines before any agent runs
python -m reviewer review https://github.com/<you>/reviewer-demo/pull/2 --model gpt-4o-mini
#    optional: `fix ... --auto-commit` shows --auto-commit being ignored, but only
#    if a fix is confirmed, so don't rely on it for the video
```

Tested locally (gpt-4o-mini, $0.002): the reviewer found 2 problems, the checkers confirmed
the `>` bug 3-0 and rejected a weak one 2-1, the fixer restored `>=`, tests passed in Docker.

Between takes: `bash reset-demo.sh` (in this folder) puts both PR branches back to the buggy versions.
