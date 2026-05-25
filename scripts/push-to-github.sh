#!/usr/bin/env bash
set -euo pipefail
GH="/tmp/gh_2.92.0_macOS_arm64/bin/gh"
REPO="moeezislammalik/ask-moeez-financial-assistant"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

if ! "$GH" auth status >/dev/null 2>&1; then
  echo "Log in first: $GH auth login -h github.com -p https -w"
  exit 1
fi

if ! "$GH" repo view "$REPO" >/dev/null 2>&1; then
  "$GH" repo create ask-moeez-financial-assistant \
    --public \
    --source=. \
    --remote=origin \
    --description "AI-Powered Financial Assistant — LangChain + OpenAI (DCF, churn, BI workflows)" \
    --push
else
  git remote remove origin 2>/dev/null || true
  git remote add origin "https://github.com/${https://github.com/moeezislammalik/ask-moeez-financial-assistant
}.git"
  git push -u origin main
fi
echo "https://github.com/${REPO}"
