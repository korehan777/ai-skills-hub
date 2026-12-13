---
name: deslop
description: Remove AI-generated code slop from a branch. Use when cleaning up AI-generated code, removing unnecessary comments, defensive checks, or type casts. Checks diff against base branch (main/master) and fixes style inconsistencies.
disable-model-invocation: true
---

# Remove AI Code Slop

Check the diff against the base branch and remove all AI-generated slop introduced in this branch.

## What to Remove

- Extra comments that a human wouldn't add or are inconsistent with the rest of the file
- Extra defensive checks or try/catch blocks that are abnormal for that area of the codebase (especially if called by trusted/validated codepaths)
- Casts to `any` to get around type issues
- Inline imports in Python (move to top of file with other imports)
- Any other style that is inconsistent with the file

## Process

1. Find the default branch name. Try these in order and use the first that works:
   - `gh repo view --json defaultBranchRef --jq .defaultBranchRef.name` (needs the GitHub CLI)
   - `git symbolic-ref --short refs/remotes/origin/HEAD` (drop the leading `origin/`)
   - `main` if `git rev-parse --verify main` succeeds, otherwise `master`
2. Get the diff against it, substituting the name found in step 1 (these commands work the same in bash and PowerShell):
   ```bash
   git diff <default-branch>...HEAD
   ```
   If you are on the default branch itself, or that diff is empty, review the uncommitted changes instead (`git diff HEAD`). If the user named files, a commit range, or a scope, use that instead.
3. Review each changed file for slop patterns
4. Remove identified slop while preserving legitimate changes
5. Report a 1-3 sentence summary of what was changed
