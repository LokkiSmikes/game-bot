#!/bin/bash

# Check if .git directory exists
if [ ! -d ".git" ]; then
  echo "Initializing new Git repository..."
  git init
else
  echo "Git repository already initialized."
fi

echo "Adding all files to staging area..."
git add .

echo "Committing changes..."
git commit -m "Automated commit: Initial setup for Viking Rise bot"

# Check if remote 'origin' already exists
if git remote get-url origin > /dev/null 2>&1; then
  echo "Remote 'origin' already exists. Setting URL..."
  git remote set-url origin git@github.com:LokkiSmikes/game-bot.git
else
  echo "Adding remote 'origin'..."
  git remote add origin git@github.com:LokkiSmikes/game-bot.git
fi

echo "Pushing changes to GitHub..."
# Assuming the default branch is 'master' or 'main'
# You might need to change 'master' to 'main' if that's your default branch
git push -u origin master || git push -u origin main

echo "Script finished."
