#!/usr/bin/env bash
# Between takes: put both PR branches back to their original (buggy) state,
# undoing any fix commit the reviewer pushed. Run from this folder.
set -euo pipefail
git fetch -q origin --tags
git push -f origin demo-start-coupons:refs/heads/add-coupon-codes
git push -f origin demo-start-format:refs/heads/add-price-formatting
echo "PR branches reset."
