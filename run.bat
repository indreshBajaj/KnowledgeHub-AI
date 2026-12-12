@echo off
REM Start KnowledgeHub-AI with the project's own virtual environment.
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    echo Project venv not found. Create it with:
    echo   py -3.13 -m venv .venv
    echo   .venv\Scripts\python.exe -m pip install -r requirements.txt
    exit /b 1
)
".venv\Scripts\python.exe" -m streamlit run app.py %*
