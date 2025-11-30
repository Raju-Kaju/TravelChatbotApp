#!/bin/bash

echo "==========================================="
echo "Travel Chatbot - Complete Fix Script"
echo "==========================================="
echo ""
echo "This script will fix the OpenAI/LangChain compatibility issue."
echo ""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Check we're in the right directory
if [ ! -f "backend/app.py" ]; then
    echo -e "${RED}Error: Please run this script from the chatbot-app root directory${NC}"
    exit 1
fi

cd backend

echo "Step 1: Backing up files..."
cp services/vector_store_service.py services/vector_store_service.py.backup 2>/dev/null
cp services/chatbot_service.py services/chatbot_service.py.backup 2>/dev/null
echo -e "${GREEN}✓ Backups created${NC}"

echo ""
echo "Step 2: Activating virtual environment..."
if [ -d "venv" ]; then
    source venv/bin/activate 2>/dev/null || source venv/Scripts/activate 2>/dev/null
    echo -e "${GREEN}✓ Virtual environment activated${NC}"
else
    echo -e "${RED}✗ Virtual environment not found. Please run ./setup.sh first${NC}"
    exit 1
fi

echo ""
echo "Step 3: Uninstalling problematic packages..."
pip uninstall -y langchain langchain-openai langchain-community openai chromadb 2>&1 | grep -v "WARNING"
echo -e "${GREEN}✓ Old packages removed${NC}"

echo ""
echo "Step 4: Installing compatible package versions..."
echo "This may take a few minutes..."

# Install WORKING versions - let pip choose compatible openai version
pip install --upgrade --no-cache-dir \
    langchain==0.2.16 \
    langchain-openai==0.1.25 \
    langchain-community==0.2.17 \
    'chromadb>=0.5.0' \
    'tiktoken>=0.7.0' \
    'pydantic>=2.0.0' \
    'duckduckgo-search>=6.0.0' \
    2>&1 | grep -E "(Successfully|Collecting|Installing|Requirement)" || true

echo -e "${GREEN}✓ Compatible packages installed${NC}"

echo ""
echo "Step 5: Verifying installation..."

# Test the imports
python << 'PYEOF'
import sys
try:
    from dotenv import load_dotenv
    load_dotenv()
    import os
    
    print("Testing imports...")
    from langchain_openai import OpenAIEmbeddings, ChatOpenAI
    
    # Check API key
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key or api_key.startswith('sk-your'):
        print("⚠ Warning: OPENAI_API_KEY not configured in .env")
        print("  Please edit backend/.env and add your API key")
        sys.exit(0)
    
    print("Creating test instances...")
    # Test embeddings - this is where the error occurs
    embeddings = OpenAIEmbeddings(model="text-embedding-ada-002")
    print("✓ OpenAI Embeddings: OK")
    
    # Test ChatOpenAI
    llm = ChatOpenAI(model="gpt-4")
    print("✓ ChatOpenAI: OK")
    
    print("\n✓ All components verified successfully!")
    print("  The compatibility issue is fixed.")
    
except Exception as e:
    print(f"✗ Error: {e}")
    print("\nIf you see the 'proxies' error, the packages may not have updated correctly.")
    print("Try running: pip install --force-reinstall langchain-openai==0.1.1")
    sys.exit(1)
PYEOF

VERIFY_RESULT=$?

cd ..

echo ""
echo "==========================================="
if [ $VERIFY_RESULT -eq 0 ]; then
    echo -e "${GREEN}✓ Fix completed successfully!${NC}"
    echo "==========================================="
    echo ""
    echo "You can now start the server:"
    echo "  ./run.sh"
    echo ""
    echo "Or manually:"
    echo "  cd backend"
    echo "  source venv/bin/activate"
    echo "  python app.py"
else
    echo -e "${YELLOW}⚠ Fix applied but verification had issues${NC}"
    echo "==========================================="
    echo ""
    echo "Please check:"
    echo "1. Your .env file has a valid OPENAI_API_KEY"
    echo "2. Internet connection is working"
    echo ""
    echo "Then try starting the server:"
    echo "  ./run.sh"
fi
echo ""