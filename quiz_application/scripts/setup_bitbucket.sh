#!/bin/bash

# Bitbucket Repository Setup for TestSelector
# This script sets up Bitbucket remote and deployment pipeline

echo "Setting up Bitbucket repository for TestSelector..."

# Add Bitbucket remote (replace with your actual Bitbucket URL)
# Format: git@bitbucket.org:your-workspace/testselector.git
# or: https://bitbucket.org/your-workspace/testselector.git

read -p "Enter your Bitbucket repository URL: " REPO_URL

git remote add origin $REPO_URL
git branch -M main

echo "Pushing to Bitbucket..."
git push -u origin main

echo "Bitbucket setup complete!"
echo ""
echo "Next steps:"
echo "1. Set up repository variables in Bitbucket Settings > Repository variables:"
echo "   - EC2_HOST: 18.136.193.4"
echo "   - EC2_USER: ubuntu"
echo "   - EC2_KEY: (base64 encoded version of your dev.pem)"
echo ""
echo "2. Enable Pipelines in Bitbucket Settings"
echo "3. The deployment will run automatically on push to main branch"