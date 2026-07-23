@echo off
REM ============================================================
REM  Sidewalk VQA - Demo chay LOCAL (PhoBERT + ViT-L/14, CPU)
REM  Chay file nay (double-click) hoac: run.bat
REM ============================================================
echo Cai thu vien (chi lan dau, co the mat vai phut)...
python -m pip install -q -r requirements.txt

echo.
echo Khoi dong server... (nap model ~10-30 giay tren CPU)
echo Khi thay dong "Uvicorn running on http://0.0.0.0:8000",
echo mo trinh duyet tai:  http://localhost:8000
echo.
python app_local.py
pause
