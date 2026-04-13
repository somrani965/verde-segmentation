@echo off
TITLE Verde Segmentation Client - Streamlit
COLOR 0A

echo.
echo ============================================
echo   💊 Verde - Segmentation Client RFM
echo   Parapharmacie Verde
echo ============================================
echo.
echo Lancement de l'application...
echo.

cd /d "%~dp0"
streamlit run app.py

pause
