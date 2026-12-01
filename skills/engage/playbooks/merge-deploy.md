Use the user's authorization for the requested actions and named environments. Check whether a merge itself
deploys or applies operational configuration and read the project's CI plan before an authorized apply. Follow
[Prove It Works](../../principle-prove-it-works/SKILL.md) for production readiness and action-specific authorization.

The scripts are in `../scripts/` and `../../commit/scripts/`.

1. List the pull requests: the ones the request names, or
   `gh search prs --author @me --state open --json url,title`.
   Run `watch-pr.sh <pr url> --max-wait 60` on each: its verdict is that pull request's state.
   Discover project requirements for the requested stages, reuse evidence for the relevant revisions, and
   identify any required check whose failure or absence blocks the corresponding action.
2. Order them: each one after what its `## Depends on` names (`deps.sh`), and the one that tells
   people about a change after the one that ships it. A stack counts as one, its bottom pull
   request, the one on the default branch: `merge.sh` on it folds the others into it first. Trail
   the order as a `decision`.
3. In that order, merge only after authorization covers the merge and its effects and the required checks for
   landing have passed. `APPROVED` → `merge.sh <pr url>`; lacking only an approval, when the user said to
   merge without one → `merge.sh <pr url> --without-approval`. Then `watch-pr.sh <pr url>` until
   `MERGED` or `RELEASE_FAILED`. `COMMENTS`, `CONFLICT` or `CI_FAILED` → the **Babysit** playbook for that
   pull request.
4. Pull requests that only lack an approval, with every check their base requires green and no word
   from the user to merge without one: list them in the reply, in merge order.
5. Before deploying or exposing the change, assess readiness for the affected behavior with Prove It Works.
   Use the project's configuration, migration and dependency checks, applicable rollout controls and signals,
   and recovery or rollback criteria. Complete the required checks for each action before taking it. Follow
   the project's deployment order and workflow within the authorized scope.
6. Confirm the running revision and run the project's authorized deployment smoke and integration checks where
   applicable. For release and post-release claims, inspect the project's authorized signals from the running
   version in the environment and window the claim covers. Keep readiness findings separate from these observations.

**Reply:** each pull request with its final verdict, what was deployed where with the run links,
and the results and outstanding checks for the requested stages, including prerequisites and remaining risks.
