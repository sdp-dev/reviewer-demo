#!/usr/bin/env bash
# One-time: create the GitHub repo, push all branches, open both demo PRs.
# Needs `gh auth login`. Run from this folder: bash setup-github.sh
set -euo pipefail
NAME="${1:-reviewer-demo}"

gh repo create "$NAME" --public --source . --remote origin --push \
  --description "Demo repo for our agentic code reviewer (COMS W4995)"
git push -u origin add-coupon-codes add-price-formatting

# Tags let reset-demo.sh restore the PR branches after a demo run commits a fix.
git tag -f demo-start-coupons add-coupon-codes
git tag -f demo-start-format add-price-formatting
git push -f origin demo-start-coupons demo-start-format

gh pr create --base main --head add-coupon-codes \
  --title "Add coupon codes" \
  --body "Adds flat-amount coupon codes (SAVE5, SAVE20) and tidies up the bulk discount calculation."
gh pr create --base main --head add-price-formatting \
  --title "Add price formatting helper" \
  --body "Adds format_price() for showing prices with a currency symbol and thousands separators."

gh pr list
