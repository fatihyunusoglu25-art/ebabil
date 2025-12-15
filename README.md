# Ebabil

Full-stack uygulama: backend (Python) + frontend.

## Yapı
- app/ : Backend
- frontend/ : Frontend
- alembic.ini : Alembic migration ayarları
- requirements.txt : Python bağımlılıkları
- .env.example : Örnek env (gerçek .env repoya konmaz)

## Kurulum (Backend)
```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
cp .env.example .env

## Veritabanı
alembic upgrade head

## Çalıştırma
uvicorn app.main:app --reload

## Frontend
cd frontend
npm install
npm run dev

## Güvenlik
.env GitHub'a gönderilmez.
```
