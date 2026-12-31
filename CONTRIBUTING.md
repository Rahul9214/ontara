# Contributing to Ontara

Start with a question from your own work, rewritten with synthetic names and identifiers.
One useful example is a planning question that should give the same answer as a
logistics question. A short reproducible report is enough to get started.

## Try the reference data

Use Python 3.12 from the repository root.

```sh
python -S -m scripts.check_contracts
```

The command generates synthetic data in memory, calculates the four metrics and checks
how all 12 example questions are routed. It needs no account, credentials or packages.
Use [the contract](docs/semantic-contract.md) to see which records count.

Try changing the question in this command. It prints the selected route without connecting to any service.

```sh
python -c "from ontara_app.routing import classify_question as route; print(route('What is our order fill rate?'))"
```

A request for overall fill rate should return `Fill Rate`. A request for the fill rate of
`SUP-003` should return `unsupported` because the metric has no supplier filter.
For impact routing, try `Who is affected by SUP-003?`. Calculate the local supplier footprint and commercial exposure with `python -S -m scripts.inspect_supplier SUP-003`.

## Share a result

- [Report an incorrect result](https://github.com/Rahul9214/ontara/issues/new?template=bug.yml) with one synthetic example, your expected result and what happened.
- [Describe a use case or a setup problem](https://github.com/Rahul9214/ontara/issues/new?template=feedback.yml) so the maintainer can reproduce it.

GitHub issues are public. Leave out customer records, company identifiers, credentials,
account URLs, session details and unredacted logs. For a security concern, use GitHub's
private reporting option if available. Keep sensitive details out of public issues and PRs.

## Find a contribution

Browse [open issues](https://github.com/Rahul9214/ontara/issues), including
[good first issues](https://github.com/Rahul9214/ontara/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).
Comment with your proposed approach before starting substantial work so contributors
can coordinate. Small reproducible bug fixes, tests, docs and feedback are welcome.
Read the [code of conduct](CODE_OF_CONDUCT.md) and [security policy](SECURITY.md).

## Change the code

Fork the repository, create a short-lived branch from `main` and install [uv](https://docs.astral.sh/uv/).
The lockfile pins the test and lint dependencies. Installing these development tools
requires network access; the standard-library quick start above does not.

```sh
uv sync --locked --dev
uv run --locked python -S -m scripts.check_contracts
uv run --locked pytest -q
uv run --locked ruff check .
git diff --check
```

For a routing change, add a test that fails first in
[the question tests](tests/test_question_contracts.py). Include a similar phrase that
must remain unsupported. Check all personas before opening the pull request.

For a formula change, explain the business definition, inclusion rules, denominator
and handling of empty inputs. Keep the reference calculation, contract and tests consistent with documented eligibility rules. During migration, record any differences from the historical implementation. Never change a reference value simply to clear a failure.

Submit one focused pull request. Include the commands you ran, any untested paths and
the expected user-visible result. A maintainer can then reproduce it with the same fixture.
Do not commit generated data or local configuration. Disclose material tool assistance
and verify the actual behavior, tests and limitations before requesting review.

After opening a PR, respond to review comments and wait for the quality check.
First-time contributors may need a maintainer to approve the workflow run.
The maintainer reviews the diff and reproducible checks before merging. A helpful
review may ask for a revision; contributors retain credit for their work.

### Maintainer review checklist

- Confirm the PR addresses the linked issue and that another contributor is not
  already working on the same scope.
- Inspect the complete changed-file list, including workflow and dependency changes,
  before approving any first-time contributor workflow. Do not grant extra access
  or expose secrets to untrusted pull requests.
- Reproduce relevant checks against the submitted revision. Verify negative cases
  and bounded execution where applicable.
- Require the remote quality job to pass on the reviewed revision before merging;
  recheck any new commits.
- Preserve author attribution, thank the contributor, and confirm the linked issue
  is resolved. Update the [changelog](CHANGELOG.md) for user-visible changes.

## Migration scope

The default contribution workflow is local and requires no paid cloud account. See the [local-first roadmap](docs/roadmap.md). Legacy warehouse files document the previous implementation; do not provision resources for this contribution workflow. Report exactly which tests ran.

## Maintainer release checklist

1. Check that `pyproject.toml`, `uv.lock` and the notes in `docs/releases/vX.Y.Z.md`
   agree on the version. Document any live integrations that were outside the test scope.
2. Review the pull request and wait for the quality job to pass.
3. For an intentional release, squash merge to the original repository's `main`
   with the exact subject `chore(release): vX.Y.Z` using numeric version components.
   A trailing GitHub PR number such as ` (#10)` is accepted.
4. Check the push run. The publish job only runs after the quality job passes.
   It stops for an existing tag, a missing notes file, a version mismatch or a newer
   head on `main`. Ordinary merges and pull request builds cannot publish.
5. Verify the tag points to the tested commit and repeat the offline check from
   the downloaded source archive.
