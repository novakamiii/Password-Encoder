#!/bin/bash
set -euo pipefail

if test -f "password.txt"; then
  rm password.txt
fi

echo "Hello World! 2025-10-20 07:18"

read -s -p "Enter your password: " user_pass
echo

echo -n "$user_pass" | python3 crypter.py
