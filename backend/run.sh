#!/bin/bash

# AI Empathy Diary Backend - Run Script

echo "Starting AI Empathy Diary Backend..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -q -r requirements.txt

# Check if .env file exists in parent directory
if [ ! -f "../.env" ]; then
    echo "ERROR: .env file not found in parent directory"
    echo "Please create ../.env with OPENROUTER_API_KEY"
    exit 1
fi

# Run the server
echo "Starting FastAPI server on http://localhost:8000"
echo "API Documentation available at http://localhost:8000/docs"
echo ""
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
