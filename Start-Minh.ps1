$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
& '.\.venv\Scripts\python.exe' 'scripts/minh_workflow.py' status
Write-Host 'State: http://localhost:8090/tasks/37/jobs/36'
Write-Host 'Landmark: http://localhost:8090/tasks/38/jobs/37'
Write-Host 'Handoff: MINH_HANDOFF.md'
