Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "   🤖 Automation Simulator Launcher" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan

# Check for Python installation
if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "[ERROR] Python is not installed or not in your PATH." -ForegroundColor Red
    Write-Host "Please install Python 3.8 or higher from https://www.python.org/"
    Read-Host "Press Enter to exit"
    exit 1
}

# Create virtual environment if it doesn't exist
if (-not (Test-Path venv)) {
    Write-Host "[INFO] Creating virtual environment..." -ForegroundColor Green
    python -m venv venv
    if ($LASTEXITCODE -ne 0) {
        Write-Host "[ERROR] Failed to create virtual environment." -ForegroundColor Red
        Read-Host "Press Enter to exit"
        exit 1
    }
}

# Activate virtual environment
Write-Host "[INFO] Activating virtual environment..." -ForegroundColor Green
if ($IsWindows) {
    . venv\Scripts\Activate.ps1
} else {
    . venv/bin/Activate.ps1
}

# Install/Update dependencies
Write-Host "[INFO] Checking dependencies..." -ForegroundColor Green
pip install .
if ($LASTEXITCODE -ne 0) {
    Write-Host "[ERROR] Failed to install dependencies." -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Run the application
Write-Host "[INFO] Starting Automation Simulator..." -ForegroundColor Green
streamlit run main.py

if ($LASTEXITCODE -ne 0) {
    Write-Host "`n[ERROR] Application exited with an error." -ForegroundColor Red
    Read-Host "Press Enter to exit"
}
