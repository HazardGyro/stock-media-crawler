# Quick Setup Script for Performance Optimization
Write-Host "🚀 Stock Media Crawler - Performance Setup" -ForegroundColor Cyan
Write-Host ""

$backendPath = Join-Path $PSScriptRoot "backend"
$envExample = Join-Path $backendPath ".env.example"
$envFile = Join-Path $backendPath ".env"

# Check if .env exists
if (Test-Path $envFile) {
    Write-Host "✓ .env file already exists" -ForegroundColor Green
}
else {
    Write-Host "📝 Creating .env file from template..." -ForegroundColor Yellow
    Copy-Item $envExample $envFile
    Write-Host "✓ Created .env file" -ForegroundColor Green
    Write-Host ""
    Write-Host "⚠️  IMPORTANT: Edit backend\.env and add your API keys!" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Get free API keys from:" -ForegroundColor Cyan
    Write-Host "  • Pexels:   https://www.pexels.com/api/" -ForegroundColor White
    Write-Host "  • Pixabay:  https://pixabay.com/api/docs/" -ForegroundColor White
    Write-Host "  • Unsplash: https://unsplash.com/developers" -ForegroundColor White
    Write-Host ""
    
    # Open .env file for editing
    $response = Read-Host "Open .env file now for editing? (y/n)"
    if ($response -eq "y") {
        notepad $envFile
    }
}

Write-Host ""
Write-Host "📦 Installing optimized dependencies..." -ForegroundColor Yellow
Set-Location $backendPath
pip install -r requirements.txt

Write-Host ""
Write-Host "✅ Setup complete!" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Make sure you've added API keys to backend\.env" -ForegroundColor White
Write-Host "2. Run .\start.ps1 to start the application" -ForegroundColor White
Write-Host ""
Write-Host "📖 See PERFORMANCE_GUIDE.md for detailed instructions" -ForegroundColor Cyan
