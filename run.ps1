# Start KnowledgeHub-AI with the project's own virtual environment.
# Usage (from the project folder):  .\run.ps1
$venvPython = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $venvPython)) {
    Write-Error "Project venv not found at $venvPython. Create it with: py -3.13 -m venv .venv; .\.venv\Scripts\python.exe -m pip install -r requirements.txt"
    exit 1
}
Set-Location $PSScriptRoot
& $venvPython -m streamlit run app.py @args
