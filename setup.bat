@echo off
REM Script to setup and run the Medicine Recommendation System on Windows

echo.
echo ╔════════════════════════════════════════════════════════╗
echo ║  Medicine Recommendation System - Setup Script         ║
echo ╚════════════════════════════════════════════════════════╝
echo.

REM Check Python installation
echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed. Please install Python 3.8+
    pause
    exit /b 1
)
echo ✓ Python found
echo.

REM Setup backend
echo Setting up backend...
cd backend
python -m venv venv
call venv\Scripts\activate.bat
echo ✓ Virtual environment created
echo.

REM Install dependencies
echo Installing Python dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt
echo ✓ Dependencies installed
echo.

REM Create .env file
echo Creating .env file...
(
echo OPENAI_API_KEY=your_openai_api_key_here
echo HOST=0.0.0.0
echo PORT=8000
echo DEBUG=True
echo LLM_PROVIDER=openai
echo OPENAI_MODEL=gpt-4-turbo-preview
echo TEMPERATURE=0.3
echo VECTOR_DB_TYPE=faiss
echo EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
echo ENABLE_EMERGENCY_DETECTION=True
) > .env
echo ✓ .env file created
echo.

echo ╔════════════════════════════════════════════════════════╗
echo ║  Setup Complete!                                       ║
echo ╚════════════════════════════════════════════════════════╝
echo.
echo Next steps:
echo 1. Update .env file with your OpenAI API key
echo 2. Start the backend:
echo    cd backend
echo    python -m uvicorn main:app --reload
echo.
echo 3. In another terminal, start the frontend:
echo    cd frontend
echo    npm install
echo    npm start
echo.
echo 4. Open http://localhost:3000 in your browser
echo.
pause
