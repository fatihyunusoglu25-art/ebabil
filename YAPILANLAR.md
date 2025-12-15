# Yapılanlar Özeti

- FastAPI iskeleti kuruldu: `app/main.py` ile public/admin router mount, healthz.
- Dizin yapısı oluşturuldu: core, api/public, api/admin, services, repositories, models, schemas, utils, migrations.
- Çekirdek ayarlar: `.env.example`, `core/config.py`, `core/database.py`, `core/security.py` (JWT, pbkdf2), `core/auth.py` (admin auth, seed), `core/rate_limit.py` (Redis destekli), `core/csrf.py` (secret tabanlı), `core/audit.py` (audit log).
- SQLAlchemy modelleri ve Alembic: tüm tablolar (kategori seed, ürün, görsel, availability_period, order/item, payment, shipment, admin_user, audit_log), migration `0001_initial.py` + `alembic.ini`.
- Pydantic şemaları: ürün, availability, order, payment, admin özet/detay DTO’ları.
- Servisler: catalog, availability, order (state guard + lead time + validasyon), payment (iyzico taslak, idempotensi), shipment.
- Public API’ler: ürün list/detay, availability, sipariş oluşturma, ödeme init/webhook (taslak), rate-limit eklendi.
- Admin API’ler: login (JWT), ürün CRUD, availability yönetimi, sipariş list/detay/status update, kargo takip ekleme, ödeme kayıtları list/detay; tüm yazma işlemlerinde CSRF ve audit log; sipariş listesinde filtre/paginasyon.
- Yardımcılar: order_number üretimi, iyzico imza placeholder, validation (telefon, email, uzunluk, pozitif değer).
- Healthz DB ping eklendi.
- Güvenlik sertleştirmeleri: CSRF secret doğrulama, webhook IP allowlist alanı, rate-limit Redis’te hazır (servis kurulmadı).
- Eksikler (bilinçli): iyzico gerçek API/imza entegrasyonu; Redis servisini kurup REDIS_URL’i ayarlama; daha kapsamlı CSRF/token mekanizması; tutarlı error response şemaları; healthcheck’in Redis/iyzico kontrolleriyle genişletilmesi.

---

Son Yapılanlar (bu sohbet, FE + görseller + DB/Server):
- Frontend: hero 3-slide carousel, kategori sayfaları, ürün detay, checkout, Ebabil sayfası hazırlandı; referans görseller public’e eklendi (hero1-3.png, story.png, cuzdan/kartlik/kilif fallbacks).
- Kategori gridleri fallback görsel kullanıyor; ikon ürün bloğu görsel detaylarla zenginleştirildi; Ebabil sayfası gerçek görsellerle güncellendi.
- Frontend env: `.env.local` -> `NEXT_PUBLIC_API_BASE=http://localhost:8000` (port değişirse güncelle).
- Backend: pbkdf2_sha256’a geçildi (bcrypt hatası çözüldü); `.env` dolduruldu; PostgreSQL initdb (C locale), rol/db `ebabil/ebabil`, DB `ebabil`; Alembic upgrade çalıştı.
- Uvicorn başlatırken port 8000 çakışması var; başka portta çalıştır (`uvicorn app.main:app --port 8001` gibi) veya 8000’i boşalt.

Eksik/Kalan:
- Backend şu an port çakışması nedeniyle çalışmıyor; yeni portta başlatıp frontend base URL’yi güncelle.
- Kategori “Daha fazla göster”/pagination henüz yok; butonla offset/limit eklenmeli.
- Hero görselleri fallback; backend’den 3 görsel sağlamak istenirse API/config ile beslenmeli.
- Checkout UI referans görseline göre sade iyileştirme yapılabilir; iyzico hâlâ taslak (bilerek).
TODO: API docs
