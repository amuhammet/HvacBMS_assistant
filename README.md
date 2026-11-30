
Fieldnote BMS Studio (HvacBMS_assistant)

React, FastAPI ve SQLite altyapısı üzerine kurulu, yerel öncelikli (local-first) bir HVAC ve Bina Yönetim Sistemi (BMS) kontrol stüdyosudur. Simüle edilmiş ve gerçek zamanlı endüstriyel saha ekipmanlarının izlenmesi, yönetilmesi ve öncelik tabanlı kontrol işlemlerinin (Read/Write) merkezi bir mimariden yürütülmesini sağlar.

🗂️ Proje Yapısı (Layout)


HvacBMS_assistant/
├── backend/                  # FastAPI Backend Servisi
│   └── app/
│       ├── main.py           # Uygulamanın ana giriş noktası & API entegrasyonu
│       ├── adapters/         # Endüstriyel Protokol Adaptörleri (Read/Write)
│       │   ├── base.py       # Standart PointValue şeması ve Soyut Adaptör Sınıfı
│       │   ├── simulator.py  # Canlı bellek içi (In-Memory) ekipman simülatörü
│       │   └── modbus.py     # Asenkron Modbus TCP ve RTU (RS-485) adaptörleri
│       ├── routers/          # API Endpoint/Rota tanımlamaları
│       │   ├── projects.py   # Proje yönetim servisleri
│       │   ├── equipment.py  # Saha ekipmanları yönetimi
│       │   ├── points.py     # Nokta (Point) konfigürasyonları
│       │   └── control.py    # Canlı veri okuma ve öncelik tabanlı yazma (Write) rotası
│       └── services/         # BMS Motoru ve Merkezi Yönetim
│           └── bms_engine.py # Adaptör yaşam döngüsü ve bağlantı yöneticisi
└── src/                      # Frontend (React + TypeScript + Vite)

🛠️ Sistem Gereksinimleri

• Python: 3.10 veya üzeri
• Node.js: 20 veya üzeri
• İşletim Sistemi: Windows 10/11, Linux veya macOS

🚀 Yerel Kurulum ve Çalıştırma


1. Frontend (Arayüz) Kurulumu

Projenin kök dizininde bir terminal açarak bağımlılıkları yükleyin ve Vite geliştirme sunucusunu başlatın:
powershell
npm install
npm run dev
Kodu dikkatli kullanın.

2. Backend (FastAPI API) Kurulumu

İkinci bir terminal açarak sanal ortamı oluşturun, bağımlılıkları yükleyin ve API sunucusunu başlatın:
powershell
# Sanal ortam oluşturma ve aktif etme (Windows PowerShell)
py -m venv .venv
.\.venv\Scripts\activate

# Bağımlılıkların yüklenmesi
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# API dizinine geçiş ve sunucunun başlatılması
Set-Location backend
..\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
Kodu dikkatli kullanın.
(Not: macOS veya Linux kullanıyorsanız sanal ortamı python3 -m venv .venv ve source .venv/bin/activate komutlarıyla aktif edebilirsiniz.)

🌐 Erişim Adresleri

• Uygulama Arayüzü (Frontend): http://localhost:5173 (Varsayılan Vite adresi)
• Backend API: http://127.0.0.1:8000
• İnteraktif API Dokümantasyonu (Swagger UI): http://127.0.0
Veritabanı Notu: SQLite veritabanı dosyası ilk başlatmada otomatik olarak backend/data/bms.db yolunda oluşturulur. Farklı bir konum belirtmek için BMS_DB_PATH ortam değişkenini kullanabilirsiniz.

🎯 Mevcut Kapsam ve Yetenekler


🖥️ Dashboard & İzleme

• Gerçek zamanlı ekipman nokta değerleri (PointValue) ve simüle edilmiş trend takipleri.
• Yerel proje, site, zon ve ekipman hiyerarşisi oluşturma ve listeleme işlemleri.

🔌 Genişletilebilir Adaptör Mimarisi (BaseAdapter)

• PointValue Standardizasyonu: Her veri noktası value, timestamp, quality ("good", "uncertain", "bad") ve unit şemasıyla taşınır.
• Simülatör Adaptörü: Test senaryoları için dinamik dalgalanma üreten bellek tabanlı okuma/yazma desteği.
• Modbus TCP Adaptörü: pymodbus tabanlı asenkron holding/input register ve coil/discrete input operasyonları.
• Modbus RTU Adaptörü: Seri port (RS-485) tabanlı saha elemanları için optimize edilmiş asenkron bağlantı desteği.

🎛️ Kontrol ve Yazma (Write) Operasyonları

• routers/control.py rotası üzerinden sahaya veya simülatöre doğrudan müdahale kabiliyeti.
• BACnet standartlarıyla uyumlu Priority (Öncelik Seviyesi - Varsayılan: 8) mekanizması desteği.

🗺️ Gelecek Planlaması (Roadmap)

• BACnet/IP Adaptörü: bacpypes tabanlı priority array uyumlu nesne kontrolü.
• MQTT & Home Assistant Entegrasyonu: IoT tabanlı edge cihazlar için broker bağlantısı.
• Sequence Execution Engine: Koşullu mantık (IF/THEN) ve zaman tabanlı senaryo (Scheduling) çalıştırma motoru.
• Gelişmiş Alarm Yönetimi: Kritik eşik aşımlarında anlık durum loglama ve WebSocket güncellemeleri.


