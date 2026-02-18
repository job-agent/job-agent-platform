#!/bin/bash
set -e

# Navigate to the job-agent-platform directory
cd "$(dirname "$0")/.."

echo "Starting infrastructure services..."
docker compose -f docker-compose.infrastructure.yml up -d

echo "Building Telegram bot image without cache..."
docker compose -f docker-compose.telegram_bot.yml build --no-cache

echo "Starting Telegram bot container with force recreate..."
docker compose -f docker-compose.telegram_bot.yml up --force-recreate "$@"
