# Governance

Strategic Intelligence is maintained as a public method. Decision history lives in each operator's private records repository, pinned to a git tag of this method.

## Material changes

These need a human maintainer's approval on a pull request. An agent may open the pull request. The author of the change does not merge it.

- The method in `core/METHOD.md`, including the decision principles and the investigation loop.
- Role definitions, and who is allowed to decide (authority).
- Redaction rules and other safety rules.
- This governance document.
- The activation rubric, when the edit changes which decisions get a deliberation.
- Schema changes that change the meaning of a stored record.

A material change includes:

1. A new file in `improvements/log/` (do not edit older entries).
2. A proposal that follows `improvements/proposal-template.md`.
3. A replay of **every** available eval case: all of `evals/cases/` in this repository, and every private case in the records repo that is in use. The replay is judged with `evals/RUBRIC.md`. There is no fixed "right answer" to substitute for the rubric.
4. Review by a different model than the author when a second model is available. The reviewer is asked to check the change against the method, and is not asked to agree.
5. Maintainer approval, then merge.

Until the maintainer merges, the change is proposed. A recommendation, a review comment, or an agent's summary is not approval.

Delegating a class of decisions from the human approver to an agent is an authority change. It is material, and it is off by default.

## Routine maintenance

Routine maintenance is a typo, a documentation clarification that does not change a rule, a record update in a private records repo, a new eval case, or an adapter fix that preserves the credential boundary.

- **This public repository:** every merge to the default branch needs maintainer review, including routine maintenance. Agents open pull requests. Agents do not merge.
- **A private records repository:** an agent may merge routine maintenance after the repository's checks pass, if the operator has allowed that. Material changes in the records repo still wait for the human maintainer. When a routine edit starts to change a rule, stop and treat it as material.

If you are unsure, treat the change as material.

## Versions, tags, rollback

- `core/METHOD.md` carries the semantic version.
- Git tags are `vMAJOR.MINOR.PATCH` and match that version. The maintainer creates the tag on the default branch after the version is merged. This repository does not retag released versions.
- Patch: wording that leaves the rules and the file contract the same.
- Minor: a compatible addition (a new optional field, a new eval case is not a method bump).
- Major: a change that makes existing records or role contracts invalid. Before 1.0, incompatible method changes bump the minor version and are still material.
- Rollback of the method is `git checkout vX.Y.Z` in the clone that runs investigations, and the same tag in any platform wrapper. Records keep the `method_version` they were written under. Do not rewrite old records to match a newer method.

The first release is `0.1.0`. Current method version is in `core/METHOD.md`. Tag `vX.Y.Z` on the default branch after that version is merged. Do not create the tag from a pull request.

## Recommended branch protection

Branch protection cannot be set from a pull request. A maintainer should configure the default branch (`main`) on the host:

- Require a pull request before merging.
- Require at least one approving review from a maintainer.
- Require the CI status check (`checks`) to pass.
- Do not allow force pushes.
- Do not allow deletion of the default branch.
- Restrict direct pushes to the default branch.
- Keep an emergency bypass rare and explicit. Using it does not make an agent the approver.

Apply the same protection on a private records repository if the host supports it. Where a ruleset can tell routine files from `core/` and `GOVERNANCE.md`, use that. Where it cannot, the policy above is still binding on agents.

## Concurrency and review load

Follow `orchestration/CONCURRENCY.md`. One investigation folder, one branch per agent run, and append-only logs keep parallel work from colliding. Review stays on the pull request. Do not "fix forward" on the default branch.
