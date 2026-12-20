# AstroPlanPro

Astronomi gözlemlerini planlamak için geliştirilmiş masaüstü uygulaması.

## Özellikler
- Astrofotoğrafi planlama
- Gözlem görünürlüğü (günlük, saatlik ve yıllık)
- Tutulma hesaplamaları
- Kuadratür hesaplamaları
- Proje yöneticisi (gözlem projelerini kaydetme)
- SIMBAD ve VSX servisleri ile yıldız sorgulama

## İndirme
Hazır Windows sürümü için [Releases](https://github.com/burakuras/AstroPlanPro/releases) sayfasına bak. Arşivi çıkarıp `AstroPlanPro.exe` dosyasını çalıştır.

## Kaynak koddan çalıştırma
    pip install numpy pandas matplotlib
    python main.py

## Proje yapısı
- `controllers/` : iş mantığı
- `views/` : arayüz
- `services/` : hesaplama ve veri servisleri
- `models/` : veri modelleri
- `config/` : ayarlar
