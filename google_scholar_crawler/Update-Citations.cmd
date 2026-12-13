@echo off
setlocal
if "%~1"=="" (
    python -B "%~dp0refresh.py" --publish
) else (
    python -B "%~dp0refresh.py" --publish "%~f1"
)
if errorlevel 1 (
    echo If Scholar blocked the request, open the following URL and expand all articles.
    echo https://scholar.google.com/citations?user=g9xvPCAAAAAJ^&hl=en^&pagesize=100
    echo Save as HTML only, then drag the HTML file onto Update-Citations.cmd.
)
pause
