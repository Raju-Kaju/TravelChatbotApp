#!/bin/bash

echo "========================================="
echo "Travel Chatbot - Configuration Check"
echo "========================================="
echo ""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

cd backend

# Check if .env exists
if [ ! -f .env ]; then
    echo -e "${RED}✗ .env file not found${NC}"
    echo -e "${YELLOW}  Run: cp .env.example .env${NC}"
    exit 1
else
    echo -e "${GREEN}✓ .env file exists${NC}"
fi

# Check if .env has the example API key
if grep -q "sk-your-actual-api-key-here" .env; then
    echo -e "${RED}✗ OPENAI_API_KEY not configured (still has example value)${NC}"
    echo -e "${YELLOW}  Please edit backend/.env and add your real API key${NC}"
    echo -e "${YELLOW}  Get your key from: https://platform.openai.com/api-keys${NC}"
    exit 1
else
    echo -e "${GREEN}✓ OPENAI_API_KEY is configured${NC}"
fi

# Check if Chroma DB path exists
CHROMA_PATH=$(grep "^CHROMA_DB_PATH=" .env | cut -d '=' -f 2)
if [ -z "$CHROMA_PATH" ]; then
    CHROMA_PATH="/home/rajutinni/lab/googleDriveSemanticSearch/data/chroma_db"
fi

if [ -d "$CHROMA_PATH" ]; then
    echo -e "${GREEN}✓ Chroma DB directory exists at: $CHROMA_PATH${NC}"
    
    # Check if it has files
    if [ "$(ls -A $CHROMA_PATH)" ]; then
        echo -e "${GREEN}✓ Chroma DB appears to have data${NC}"
    else
        echo -e "${YELLOW}⚠ Chroma DB directory is empty${NC}"
        echo -e "${YELLOW}  You may need to index documents first${NC}"
    fi
else
    echo -e "${RED}✗ Chroma DB directory not found at: $CHROMA_PATH${NC}"
    echo -e "${YELLOW}  Please create it or update CHROMA_DB_PATH in .env${NC}"
fi

# Check Python dependencies
if [ -d "venv" ]; then
    echo -e "${GREEN}✓ Python virtual environment exists${NC}"
    
    # Try to activate and check for key packages
    source venv/bin/activate 2>/dev/null || source venv/Scripts/activate 2>/dev/null
    
    if python -c "import flask" 2>/dev/null; then
        echo -e "${GREEN}✓ Flask is installed${NC}"
    else
        echo -e "${RED}✗ Flask not found${NC}"
        echo -e "${YELLOW}  Run: pip install -r requirements.txt${NC}"
    fi
    
    if python -c "import langchain" 2>/dev/null; then
        echo -e "${GREEN}✓ LangChain is installed${NC}"
    else
        echo -e "${RED}✗ LangChain not found${NC}"
        echo -e "${YELLOW}  Run: pip install -r requirements.txt${NC}"
    fi
    
    if python -c "import openai" 2>/dev/null; then
        echo -e "${GREEN}✓ OpenAI package is installed${NC}"
    else
        echo -e "${RED}✗ OpenAI package not found${NC}"
        echo -e "${YELLOW}  Run: pip install -r requirements.txt${NC}"
    fi
    
    if python -c "import chromadb" 2>/dev/null; then
        echo -e "${GREEN}✓ ChromaDB is installed${NC}"
    else
        echo -e "${RED}✗ ChromaDB not found${NC}"
        echo -e "${YELLOW}  Run: pip install -r requirements.txt${NC}"
    fi
else
    echo -e "${RED}✗ Python virtual environment not found${NC}"
    echo -e "${YELLOW}  Run: ./setup.sh${NC}"
fi

cd ..

# Check frontend dependencies
if [ -d "frontend/node_modules" ]; then
    echo -e "${GREEN}✓ Frontend dependencies installed${NC}"
else
    echo -e "${RED}✗ Frontend dependencies not installed${NC}"
    echo -e "${YELLOW}  Run: cd frontend && npm install${NC}"
fi

echo ""
echo "========================================="
echo "Configuration Check Complete"
echo "========================================="
echo ""
echo "Next steps:"
echo "1. Fix any issues shown above"
echo "2. Run: ./run.sh to start the servers"
echo ""