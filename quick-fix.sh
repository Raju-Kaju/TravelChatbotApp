#!/bin/bash
cd backend

# Backup files
cp services/vector_store_service.py services/vector_store_service.py.backup
cp services/chatbot_service.py services/chatbot_service.py.backup

# Fix vector_store_service.py
sed -i 's/openai_api_key=Config.OPENAI_API_KEY,//' services/vector_store_service.py
sed -i 's/openai_api_key=Config.OPENAI_API_KEY//' services/vector_store_service.py

# Fix chatbot_service.py
sed -i 's/openai_api_key=Config.OPENAI_API_KEY,//' services/chatbot_service.py
sed -i 's/openai_api_key=Config.OPENAI_API_KEY//' services/chatbot_service.py

# Update packages
source venv/bin/activate
pip install --upgrade langchain-openai==0.0.5 langchain-community==0.0.20 openai==1.12.0

echo "✓ Fixes applied! Restart the server."