#!/bin/bash
# Sync scratchpad work products to the evidence branch worktree, commit and push. Usage: sync_evidence.sh "<subject>"
set -e
SP=/tmp/claude-0/s/820534643000/scratchpad
WT=/tmp/claude-0/s/820534643000/wt_evidence
DEST=$WT/evidence/2026-12-06-v13-review
mkdir -p $DEST
rm -rf $DEST; mkdir -p $DEST; (cd $SP && tar --exclude='__pycache__' --exclude='*.pkl' --exclude='*.pyc' --exclude='wt_base' --exclude='pr_*.md' -cf - .) | tar -xf - -C $DEST
cd $WT
git add -A evidence
if git diff --cached --quiet; then echo "nothing to commit"; exit 0; fi
git commit -q -F - <<MSG
[design] evidence: ${1:-v13 review work products}

Scratch work products of the v13 review (audits, critiques, triage,
saliency, I/O evaluation, ledgers), kept on this evidence branch only.
Not for merge to main (CLAUDE.md §0: an adversarial pass is a stage, not
a deliverable); preserved against container loss at Jordan's request.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Ub36iMdMvbZYRBKD1qApPs
MSG
git push -q -u origin claude/serene-allen-dx8w3e-evidence 2>&1 | tail -1
git log --oneline -1
