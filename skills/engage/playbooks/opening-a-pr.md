### Opening a PR

Invoked at the end of every code playbook.

Work from a git worktree off trunk (the engineer's, or one from `../scripts/worktree.sh`), and keep unrelated work out of it. Run the `code-simplifier` agent over the diff before commit, per the adapter, and the **no-comments** skill before review.

Open the pull request with the **commit** skill, passing it the worktree, the run folder, the task id when there is one, and the pull request this one depends on. It picks the branch, writes the title as `type(scope): subject` naming a real symbol when one carries the change, fills its template from `task.md` and the trail, stacks dependent work by base branch, and opens the PR ready for review, never as a draft. Write the body through the **technical-writing** skill: a one-minute briefing under 40 lines.

Opening a PR does not start a babysit. The calling playbook says when to run **Babysit**.
