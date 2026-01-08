@echo off
echo Starting Water Consumption Anomaly Detection System...
echo.
echo Ensure you have installed dependencies: pip install -r backend\requirements.txt
echo.
echo Starting Backend Server...
cd backend
start "Water Anomaly Backend" python -m uvicorn app.main:app --reload --port 8001
cd ..
echo.
echo Server should be running at http://127.0.0.1:8001
echo Opening Dashboard in your browser in 5 seconds...
timeout /t 5
start http://127.0.0.1:8001
echo.
echo Done. You can verify the server by checking the opened terminal window.
pause
