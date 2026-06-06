#!/bin/bash
# Script to setup and run the Medicine Recommendation System

echo "╔════════════════════════════════════════════════════════╗"
echo "║  Medicine Recommendation System - Setup Script         ║"
echo "╚════════════════════════════════════════════════════════╝"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Python installation
echo -e "\n${YELLOW}Checking Python installation...${NC}"
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Python 3 is not installed. Please install Python 3.8+${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Python 3 found${NC}"

# Setup backend
echo -e "\n${YELLOW}Setting up backend...${NC}"
cd backend
python3 -m venv venv

# Activate virtual environment
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi

echo -e "${GREEN}✓ Virtual environment created${NC}"

# Install dependencies
echo -e "\n${YELLOW}Installing Python dependencies...${NC}"
pip install --upgrade pip
pip install -r requirements.txt
echo -e "${GREEN}✓ Dependencies installed${NC}"

# Setup frontend
echo -e "\n${YELLOW}Setting up frontend...${NC}"
cd ../frontend
if ! command -v npm &> /dev/null; then
    echo -e "${RED}npm is not installed. Please install Node.js${NC}"
    exit 1
fi
npm install
echo -e "${GREEN}✓ Frontend dependencies installed${NC}"

# Create .env file
echo -e "\n${YELLOW}Creating .env file...${NC}"
cd ../backend
cat > .env << EOF
OPENAI_API_KEY=your_openai_api_key_here
HOST=0.0.0.0
PORT=8000
DEBUG=True
LLM_PROVIDER=openai
OPENAI_MODEL=gpt-4-turbo-preview
TEMPERATURE=0.3
VECTOR_DB_TYPE=faiss
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
ENABLE_EMERGENCY_DETECTION=True
EOF

echo -e "${GREEN}✓ .env file created${NC}"

echo -e "\n${GREEN}╔════════════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║  Setup Complete!                                       ║${NC}"
echo -e "${GREEN}╚════════════════════════════════════════════════════════╝${NC}"

echo -e "\n${YELLOW}Next steps:${NC}"
echo "1. Update .env file with your OpenAI API key"
echo "2. Start the backend:"
echo "   cd backend"
echo "   python -m uvicorn main:app --reload"
echo ""
echo "3. In another terminal, start the frontend:"
echo "   cd frontend"
echo "   npm start"
echo ""
echo "4. Open http://localhost:3000 in your browser"
