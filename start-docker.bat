@echo off
echo ========================================
echo       BLOOMORA DOCKER STARTER
echo ========================================
if not exist .env (
  echo [ERROR] File .env belum ada.
  echo Copy .env.example menjadi .env terlebih dahulu.
  pause
  exit /b 1
)
docker compose up --build
pause
