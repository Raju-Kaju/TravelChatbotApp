#!/bin/bash

echo "========================================="
echo "Travel Chatbot - Setup Script"
echo "========================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check prerequisites
echo "Checking prerequisites..."

# Check Python
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python 3 is not installed${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Python 3 found${NC}"

# Check Node.js
if ! command -v node &> /dev/null; then
    echo -e "${RED}❌ Node.js is not installed${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Node.js found${NC}"

# Check npm
if ! command -v npm &> /dev/null; then
    echo -e "${RED}❌ npm is not installed${NC}"
    exit 1
fi
echo -e "${GREEN}✓ npm found${NC}"

echo ""
echo "========================================="
echo "Setting up Backend"
echo "========================================="

cd backend

# Create virtual environment
echo "Creating Python virtual environment..."
python3 -m venv venv

# Activate virtual environment
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi

# Install Python dependencies
echo "Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "Creating .env file from .env.example..."
    cp .env.example .env
    echo -e "${GREEN}✓ .env file created${NC}"
    echo -e "${YELLOW}⚠️  IMPORTANT: Please edit backend/.env and add your OPENAI_API_KEY${NC}"
    echo -e "${YELLOW}   1. Open backend/.env in a text editor${NC}"
    echo -e "${YELLOW}   2. Replace 'sk-your-actual-api-key-here' with your real API key${NC}"
    echo -e "${YELLOW}   3. Get your API key from: https://platform.openai.com/api-keys${NC}"
else
    echo -e "${GREEN}✓ .env file already exists${NC}"
    # Check if API key is still the default
    if grep -q "sk-your-actual-api-key-here" .env; then
        echo -e "${YELLOW}⚠️  WARNING: .env file still has the example API key${NC}"
        echo -e "${YELLOW}   Please update OPENAI_API_KEY in backend/.env${NC}"
    else
        echo -e "${GREEN}✓ OPENAI_API_KEY appears to be configured${NC}"
    fi
fi

# Check for Chroma DB
if [ ! -d "/home/rajutinni/lab/googleDriveSemanticSearch/data/chroma_db ]; then
    echo -e "${YELLOW}⚠️  Vector database not found at data/chroma_db${NC}"
    echo -e "${YELLOW}   Please ensure your Chroma DB is available before running${NC}"
fi

cd ..

echo ""
echo "========================================="
echo "Setting up Frontend"
echo "========================================="

cd frontend

# Install npm dependencies
echo "Installing npm dependencies..."
npm install

cd ..

echo ""
echo "========================================="
echo "Setup Complete!"
echo "========================================="
echo ""
echo "Next steps:"
echo "1. Edit backend/.env and add your OPENAI_API_KEY"
echo "2. Ensure your Chroma DB is at backend/data/chroma_db"
echo "3. Run ./run.sh to start both servers"
echo ""
echo "Or start them individually:"
echo "  Backend:  cd backend && source venv/bin/activate && python app.py"
echo "  Frontend: cd frontend && npm start"
echo ""
