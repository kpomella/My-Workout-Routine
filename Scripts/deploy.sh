#!/usr/bin/env bash
set -e

# Ensure PATH includes local binaries
export PATH="$HOME/.local/bin:$HOME/bin:$PATH"

PROJECT_ROOT="/storage/emulated/10/Antigravity/Workout"
cd "$PROJECT_ROOT"

echo "=========================================="
echo " Deploying Workout Routine to Firebase"
echo " Project: my-workout-routine-5c07f"
echo "=========================================="

firebase deploy --only hosting --project my-workout-routine-5c07f

echo ""
echo " Successfully deployed! Live at:"
echo " https://my-workout-routine-5c07f.web.app"
echo " https://my-workout-routine-5c07f.firebaseapp.com"
