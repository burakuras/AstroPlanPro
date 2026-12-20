from datetime import datetime, timedelta
from astropy.coordinates import SkyCoord, AltAz
from astropy.time import Time
from astropy import units as u
from config.settings import OBSERVER_LOC

# 17'x13' FOV ve max 11 kadir için özenle seçilmiş Derin Uzay Cisimleri (DSO)
DSO_CATALOG = [
    {"name": "M57 (Ring Nebula)", "ra": 283.396, "dec": 33.029, "mag": 8.8, "size": "1.4'x1.0'", "type": "Planetary Nebula"},
    {"name": "M27 (Dumbbell Nebula)", "ra": 299.901, "dec": 22.717, "mag": 7.5, "size": "8.0'x5.7'", "type": "Planetary Nebula"},
    {"name": "M13 (Hercules Cluster)", "ra": 250.422, "dec": 36.460, "mag": 5.8, "size": "20.0'", "type": "Globular Cluster"},
    {"name": "M51 (Whirlpool Galaxy)", "ra": 202.469, "dec": 47.195, "mag": 8.4, "size": "11.2'x6.9'", "type": "Galaxy"},
    {"name": "M82 (Cigar Galaxy)", "ra": 148.968, "dec": 69.679, "mag": 8.4, "size": "11.2'x4.3'", "type": "Galaxy"},
    {"name": "M1 (Crab Nebula)", "ra": 83.633, "dec": 22.014, "mag": 8.4, "size": "6.0'x4.0'", "type": "Supernova Remnant"},
    {"name": "NGC 2392 (Eskimo Nebula)", "ra": 112.306, "dec": 20.914, "mag": 9.1, "size": "0.9'", "type": "Planetary Nebula"},
    {"name": "M76 (Little Dumbbell)", "ra": 25.611, "dec": 51.576, "mag": 10.1, "size": "2.7'x1.8'", "type": "Planetary Nebula"},
    {"name": "NGC 7662 (Blue Snowball)", "ra": 351.465, "dec": 42.550, "mag": 8.6, "size": "0.6'", "type": "Planetary Nebula"},
    {"name": "M104 (Sombrero Galaxy)", "ra": 189.997, "dec": -11.623, "mag": 8.0, "size": "9.0'x4.0'", "type": "Galaxy"},
    {"name": "M64 (Black Eye Galaxy)", "ra": 194.181, "dec": 21.683, "mag": 8.5, "size": "10.0'x5.4'", "type": "Galaxy"},
    {"name": "M97 (Owl Nebula)", "ra": 168.697, "dec": 55.019, "mag": 9.9, "size": "3.4'x3.3'", "type": "Planetary Nebula"},
    {"name": "M101 (Pinwheel Galaxy)", "ra": 210.802, "dec": 54.349, "mag": 7.9, "size": "22.0'", "type": "Galaxy (Core)"},
    {"name": "NGC 6543 (Cat's Eye Nebula)", "ra": 269.639, "dec": 66.633, "mag": 8.1, "size": "0.3'", "type": "Planetary Nebula"}
]

class DSOService:
    @staticmethod
    def get_best_targets(date_str: str, max_dec: float = 72.0, max_mag: float = 11.0) -> list:
        # Gece aralığı (UTC 15:00 - Ertesi Gün 03:00 / TSİ 18:00 - 06:00)
        dt_start_utc = datetime.strptime(date_str, "%Y-%m-%d").replace(hour=15, minute=0, second=0)
        times_utc = [dt_start_utc + timedelta(hours=i) for i in range(13)]
        
        candidates = []
        
        for dso in DSO_CATALOG:
            # Temel filtreler: Deklinasyon ve Parlaklık
            if dso["dec"] > max_dec or dso["mag"] > max_mag:
                continue
                
            target = SkyCoord(ra=dso["ra"]*u.deg, dec=dso["dec"]*u.deg, frame='icrs')
            
            # Gece boyunca ulaştığı maksimum yüksekliği ve zamanını bul
            max_alt = -10.0
            best_time_utc = None
            
            for t_utc in times_utc:
                astro_t = Time(t_utc)
                frame = AltAz(obstime=astro_t, location=OBSERVER_LOC)
                alt = target.transform_to(frame).alt.degree
                
                if alt > max_alt:
                    max_alt = alt
                    best_time_utc = t_utc
            
            # Eğer gece boyunca en az 30 dereceye çıkıyorsa adaydır
            if max_alt >= 30.0:
                local_time = best_time_utc + timedelta(hours=3)
                candidates.append({
                    "name": dso["name"],
                    "type": dso["type"],
                    "mag": dso["mag"],
                    "size": dso["size"],
                    "max_alt": round(max_alt, 1),
                    "best_time": local_time.strftime("%H:%M")
                })
                
        # En yüksek irtifaya ulaşanları (en iyi gözlem) en üste sırala
        candidates.sort(key=lambda x: x["max_alt"], reverse=True)
        return candidates