---
name: smart-commit
description: Analyze changes, create logical commits with conventional messages, and push. Use when the user runs /smart-commit or asks to group, commit, and push their changes (optionally creating a branch and/or PR).
user-invocable: true
argument-hint: "[--auto|-a] [--pr|-p] [--new-branch|-n [name]]"
allowed-tools: Bash(git:*), Bash(gh:*)
---

## Context

- Current git status: !`git status`
- Current git diff: !`git diff`
- Recent commits: !`git log --oneline -5`
- Current branch: !`git branch --show-current`
- Base branch: !`git rev-parse --abbrev-ref origin/HEAD`

## Arguments

Arguments: $ARGUMENTS

### Supported flags:
- `--auto` or `-a`: Skip approval, commit automatically
- `--pr` or `-p`: Create a pull request after pushing
- `--new-branch [name]` or `-n [name]`: Create and checkout a new branch before committing
  - If name is provided, use it
  - If name is omitted, generate a semantic branch name based on changes (e.g., `feat/add-user-authentication`)

## Instructions

### Step 1: Parse arguments
Check if arguments contain:
- `--new-branch [name]` or `-n [name]`: Extract branch name if provided, otherwise will generate one
- `--pr` or `-p`: Flag to create PR
- `--auto` or `-a`: Flag to skip approval

### Step 2: Analyze and group changes
1. Analyze the changes shown above and group them logically by feature, fix, or scope
2. For each group, propose a conventional commit message following the format: `<type>[scope]: description`
   - Types: feat, fix, docs, style, refactor, test, chore
   - Keep descriptions under 60 characters
3. Determine the primary change type (feat, fix, refactor, etc.) for branch naming

### Step 3: Create new branch (if --new-branch or -n)
If new branch flag is present:
1. If branch name was provided in args, use it
2. If no name provided, generate semantic branch name: `<type>/<short-description>`
   - Use the primary commit type (feat, fix, refactor, etc.)
   - Use kebab-case description based on the main change
   - Example: `feat/add-logout-button`, `fix/null-pointer-exception`
3. Run `git checkout -b <branch-name>`
4. Confirm branch was created

### Step 4: Get approval (unless --auto)
- If args contains `--auto` or `-a`: skip to step 5 (no approval needed)
- Otherwise: present all proposed commit groups to the user and wait for explicit approval before proceeding

### Step 5: Execute commits
Execute `git add` and `git commit` for each group sequentially

### Step 6: Push
Push all commits to the current branch with `git push -u origin <current-branch>`

### Step 7: Create PR (if --pr or -p)
If PR flag is present:
1. Get the list of commits being included: `git log <base-branch>..HEAD --oneline`
2. Analyze all commits to generate PR content
3. Create PR using `gh pr create` with the following template format:

```
gh pr create --title "<type>[scope]: <summary>" --body "$(cat <<'EOF'
## Description

<Summary of changes based on commits. Include motivation and context.>

Fixes # (issue) <!-- Remove if no issue -->

## Type of change

- [ ] Bug fix (non-breaking change which fixes an issue)
- [ ] New feature (non-breaking change which adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] This change requires a documentation update

## How Has This Been Tested?

- [ ] Unit Test
- [ ] Integration Test

## Checklist:

- [x] My code follows the style guidelines of this project
- [ ] I have performed a self-review of my own code
- [ ] I have commented my code, particularly in hard-to-understand areas
- [ ] I have made corresponding changes to the documentation
- [ ] My changes generate no new warnings
- [ ] I have added tests that prove my fix is effective or that my feature works
- [ ] New and existing unit tests pass locally with my changes
- [ ] Any dependent changes have been merged and published in downstream modules
- [ ] I have checked my code and corrected any misspellings

---
🤖 Generated with [Claude Code](https://claude.ai/code)
EOF
)"
```

4. Mark the appropriate "Type of change" checkbox based on commit types (feat = New feature, fix = Bug fix, etc.)
5. Return the PR URL to the user

## Examples

- `/smart-commit` - Analyze, approve, commit, push
- `/smart-commit -a` - Analyze, commit, push (no approval)
- `/smart-commit --pr` - Analyze, approve, commit, push, create PR
- `/smart-commit -n --pr -a` - Create branch (auto-named), commit (no approval), push, create PR
- `/smart-commit --new-branch feat/my-feature --pr` - Create named branch, approve, commit, push, create PR
- `/smart-commit -n -p` - Create branch (auto-named), approve, commit, push, create PR
