#!/bin/bash

echo "========================================="
echo "Travel Chatbot - Starting Servers"
echo "========================================="
echo ""

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "Shutting down servers..."
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    exit 0
}

trap cleanup SIGINT SIGTERM

# Start backend
echo -e "${BLUE}Starting Backend Server...${NC}"
cd backend

# Activate virtual environment
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi

# Start backend in background
python app.py &
BACKEND_PID=$!

cd ..

# Wait for backend to start
echo "Waiting for backend to initialize..."
sleep 3

# Start frontend
echo -e "${BLUE}Starting Frontend Server...${NC}"
cd frontend
npm start &
FRONTEND_PID=$!

cd ..

echo ""
echo "========================================="
echo -e "${GREEN}✓ Servers Started!${NC}"
echo "========================================="
echo ""
echo -e "Backend:  ${BLUE}http://localhost:5001${NC}"
echo -e "Frontend: ${BLUE}http://localhost:4200${NC}"
echo ""
echo "Press Ctrl+C to stop both servers"
echo ""

# Wait for processes
wait
