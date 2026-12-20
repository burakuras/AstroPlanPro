# AstroPlanPro

Örten çift yıldız (eclipsing binary) gözlemcileri için geliştirilmiş Python/Tkinter masaüstü gözlem planlayıcı. Varsayılan gözlem konumu Ankara Üniversitesi Kreiken Gözlemevi'dir.

## Özellikler
- **Projects:** Yıldız listelerini (ad, RA, Dec, epoch, periyot) JSON proje dosyaları olarak oluşturma ve yönetme
- **Minima:** Seçilen gece için birincil ve ikincil minimum (evre 0.0 ve 0.5) zamanlarını HJD düzeltmesiyle hesaplama, gözlem penceresi ve irtifa bilgisi
- **Quadrature:** Kuadratür (evre 0.25 ve 0.75) zamanları ve gözlem aralığı
- **Hourly:** Saatlik gözlem planı
- **Daily Vis:** Günlük görünürlük
- **Yearly Vis:** Yıllık görünürlük analizi
- **Deep Sky:** Seçilen gece için en yüksek irtifaya çıkan derin uzay cisimlerini (M57, M27, M13, M51 vb.) listeleyen astrofotoğrafi hedef önerisi
- **Veri servisleri:** Koordinatlar Simbad'den, periyot ve epoch bilgisi VSX (yoksa GCVS) kataloğundan otomatik çekilir

## İndirme
Hazır Windows sürümü için [Releases](https://github.com/burakuras/AstroPlanPro/releases) sayfasına bak. Arşivi çıkarıp `AstroPlanPro.exe` dosyasını çalıştır. `_internal` klasörü exe ile aynı yerde kalmalıdır.

## Kaynak koddan çalıştırma
Python 3.10 veya üzeri önerilir.

    pip install astropy astroquery numpy
    python main.py

Simbad ve VSX sorguları için internet bağlantısı gerekir.

## Gözlem konumunu değiştirme
Konum ve saat dilimi `config/settings.py` içinde tanımlıdır. Kendi gözlem yerin için şu değerleri değiştir:

- `LOCATION_NAME`
- `LATITUDE`
- `LONGITUDE`
- `ELEVATION`
- `UTC_OFFSET`

Not: Gözlem penceresi
