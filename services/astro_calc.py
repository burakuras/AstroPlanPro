import math
from datetime import datetime, timedelta
from typing import List, Tuple
from astropy.coordinates import SkyCoord, AltAz
from astropy.time import Time
from astropy import units as u
from config.settings import OBSERVER_LOC, UTC_OFFSET
from models.star import Star
import warnings
warnings.filterwarnings('ignore')

class AstroCalcService:
    @staticmethod
    def round_minute(dt: datetime) -> datetime:
        """Saniyeleri kesip atmak yerine en yakın dakikaya matematiksel olarak yuvarlar."""
        if dt.second >= 30:
            dt = dt + timedelta(minutes=1)
        return dt.replace(second=0, microsecond=0)

    @staticmethod
    def get_altitude(target_coord, dt_utc: datetime) -> float:
        """Doğrudan UTC kabul ederek AltAz hesaplaması yapar."""
        astro_t = Time(dt_utc)
        frame = AltAz(obstime=astro_t, location=OBSERVER_LOC)
        return target_coord.transform_to(frame).alt.degree

    @staticmethod
    def calculate_daily_plan(stars: List[Star], date_str: str) -> List[dict]:
        """Minimum Finder (Fotometri için 0.0 ve 0.5 evreleri)"""
        events = []
        
        # Gözlem Penceresi (UTC: 15:00 - Ertesi Gün 05:00) 
        # AÜKR için yerel saat 18:00 - 08:00 aralığına denk gelir.
        dt_start_utc = datetime.strptime(date_str, "%Y-%m-%d").replace(hour=15, minute=0, second=0)
        dt_end_utc = dt_start_utc + timedelta(hours=14)
        
        astro_t_start = Time(dt_start_utc)
        astro_t_end = Time(dt_end_utc)
        
        for s in stars:
            target = SkyCoord(ra=s.ra*u.deg, dec=s.dec*u.deg, frame='icrs')
            
            # Başlangıç ve bitiş Epoch'larını (E) HJD bazında buluyoruz
            ltt_start = astro_t_start.light_travel_time(target, location=OBSERVER_LOC)
            hjd_start = (astro_t_start + ltt_start).jd
            
            ltt_end = astro_t_end.light_travel_time(target, location=OBSERVER_LOC)
            hjd_end = (astro_t_end + ltt_end).jd
            
            E_start = math.floor((hjd_start - s.epoch) / s.period) - 1
            E_end = math.floor((hjd_end - s.epoch) / s.period) + 2
            
            obs_window_hours = s.period * 24 * 0.25
            half_window = timedelta(hours=obs_window_hours / 2.0)
            
            for E in range(E_start, E_end + 1):
                # 1. ve 2. minimumlar için döngü (Evre: 0.0 ve 0.5)
                for phase_offset, min_type, tag in [(0.0, "1st Min", "eclipse_primary"), (0.5, "2nd Min", "eclipse_secondary")]:
                    
                    # Tam minimumun gerçekleşeceği kesin HJD anı
                    target_hjd = s.epoch + (E + phase_offset) * s.period
                    
                    # HJD'den kusursuz UTC'yi çekiyoruz (Milisaniye hassasiyeti için 2 iterasyon)
                    t_utc = Time(target_hjd, format='jd')
                    for _ in range(2): 
                        ltt = t_utc.light_travel_time(target, location=OBSERVER_LOC)
                        t_utc = Time(target_hjd - ltt.jd, format='jd')
                    
                    dt_utc = t_utc.datetime
                    dt_utc_rounded = AstroCalcService.round_minute(dt_utc)
                    
                    # Bu minimum, UTC gece penceremize düşüyorsa:
                    if dt_start_utc <= dt_utc_rounded <= dt_end_utc:
                        obs_start = AstroCalcService.round_minute(dt_utc_rounded - half_window)
                        obs_end = AstroCalcService.round_minute(dt_utc_rounded + half_window)
                        
                        alt_min = AstroCalcService.get_altitude(target, dt_utc_rounded)
                        alt_start = AstroCalcService.get_altitude(target, obs_start)
                        alt_end = AstroCalcService.get_altitude(target, obs_end)
                        
                        # Gözlem süresince yıldız ufkun üzerindeyse listeye dahil et
                        if alt_min > 0 or alt_start > 0 or alt_end > 0:
                            
                            # Ekrana basılacak saatlere TSİ (UTC_OFFSET) ekliyoruz
                            local_min = dt_utc_rounded + timedelta(hours=UTC_OFFSET)
                            local_start = obs_start + timedelta(hours=UTC_OFFSET)
                            local_end = obs_end + timedelta(hours=UTC_OFFSET)

                            events.append({
                                "star_name": s.name,
                                "min_type": min_type,
                                "min_time": local_min.strftime("%H:%M"),
                                "obs_start": local_start.strftime("%H:%M"),
                                "obs_end": local_end.strftime("%H:%M"),
                                "alt_start": round(alt_start, 1),
                                "alt_min": round(alt_min, 1),
                                "exact_phase": phase_offset, 
                                "tag": tag,
                                "dt_utc": dt_utc_rounded  # Sıralama işlemi UTC ile yapılıyor
                            })
                            
        # UTC zamanına göre kronolojik sırala
        events.sort(key=lambda x: x["dt_utc"])
        for ev in events:
            del ev["dt_utc"] 
            
        return events

    @staticmethod
    def calculate_quadrature_plan(stars: List[Star], date_str: str) -> List[dict]:
        """Quadrature Finder (Tayf/Spektroskopi için 0.25 ve 0.75 evreleri)"""
        events = []
        dt_start_utc = datetime.strptime(date_str, "%Y-%m-%d").replace(hour=15, minute=0, second=0)
        dt_end_utc = dt_start_utc + timedelta(hours=14)
        
        astro_t_start = Time(dt_start_utc)
        astro_t_end = Time(dt_end_utc)
        
        for s in stars:
            target = SkyCoord(ra=s.ra*u.deg, dec=s.dec*u.deg, frame='icrs')
            
            ltt_start = astro_t_start.light_travel_time(target, location=OBSERVER_LOC)
            hjd_start = (astro_t_start + ltt_start).jd
            
            ltt_end = astro_t_end.light_travel_time(target, location=OBSERVER_LOC)
            hjd_end = (astro_t_end + ltt_end).jd
            
            E_start = math.floor((hjd_start - s.epoch) / s.period) - 1
            E_end = math.floor((hjd_end - s.epoch) / s.period) + 2
            
            obs_window_hours = s.period * 24 * 0.25 
            half_window = timedelta(hours=obs_window_hours / 2.0)
            
            for E in range(E_start, E_end + 1):
                # 0.25 (Quad 1) ve 0.75 (Quad 2) fazları aranıyor
                for phase_offset, quad_type, tag in [(0.25, "Quad 1 (0.25)", "quad1"), (0.75, "Quad 2 (0.75)", "quad2")]:
                    
                    target_hjd = s.epoch + (E + phase_offset) * s.period
                    t_utc = Time(target_hjd, format='jd')
                    for _ in range(2): 
                        ltt = t_utc.light_travel_time(target, location=OBSERVER_LOC)
                        t_utc = Time(target_hjd - ltt.jd, format='jd')
                    
                    dt_utc = t_utc.datetime
                    dt_utc_rounded = AstroCalcService.round_minute(dt_utc)
                    
                    if dt_start_utc <= dt_utc_rounded <= dt_end_utc:
                        obs_start = AstroCalcService.round_minute(dt_utc_rounded - half_window)
                        obs_end = AstroCalcService.round_minute(dt_utc_rounded + half_window)
                        
                        alt_quad = AstroCalcService.get_altitude(target, dt_utc_rounded)
                        alt_start = AstroCalcService.get_altitude(target, obs_start)
                        alt_end = AstroCalcService.get_altitude(target, obs_end)
                        
                        if alt_quad > 0 or alt_start > 0 or alt_end > 0:
                            local_quad = dt_utc_rounded + timedelta(hours=UTC_OFFSET)
                            local_start = obs_start + timedelta(hours=UTC_OFFSET)
                            local_end = obs_end + timedelta(hours=UTC_OFFSET)

                            events.append({
                                "star_name": s.name,
                                "quad_type": quad_type,
                                "quad_time": local_quad.strftime("%H:%M"),
                                "obs_start": local_start.strftime("%H:%M"),
                                "obs_end": local_end.strftime("%H:%M"),
                                "alt_start": round(alt_start, 1),
                                "alt_quad": round(alt_quad, 1),
                                "exact_phase": phase_offset, 
                                "tag": tag,
                                "dt_utc": dt_utc_rounded 
                            })
                            
        events.sort(key=lambda x: x["dt_utc"])
        for ev in events: del ev["dt_utc"] 
        return events

    @staticmethod
    def calculate_hourly_plan(stars: List[Star], date_str: str) -> List[dict]:
        """Hourly Planner (Saat başı yükseklik ve evre taraması)"""
        events = []
        
        # Gözlem aralığı: Yerel saat 18:00'den ertesi gün 06:00'ya kadar (Toplam 13 saatlik periyot)
        dt_start_local = datetime.strptime(date_str, "%Y-%m-%d").replace(hour=18, minute=0, second=0)
        
        for i in range(13):
            dt_local = dt_start_local + timedelta(hours=i)
            # Hesaplama için UTC'ye dön
            dt_utc = dt_local - timedelta(hours=UTC_OFFSET)
            astro_t = Time(dt_utc)
            
            for s in stars:
                target = SkyCoord(ra=s.ra*u.deg, dec=s.dec*u.deg, frame='icrs')
                
                # Orijinal hesaplama: HJD = UTC + LTT
                ltt = astro_t.light_travel_time(target, location=OBSERVER_LOC)
                hjd = (astro_t + ltt).jd
                
                phase = ((hjd - s.epoch) / s.period) % 1.0
                if phase < 0: 
                    phase += 1.0
                
                alt = AstroCalcService.get_altitude(target, dt_utc)
                
                # Durum ve Renk Etiketleri (Tag)
                stat, tag = "Observable", "normal"
                if alt < 0:
                    stat, tag = "Below Horizon", "horizon"
                elif alt < 20:
                    stat, tag = "Low Altitude", "low"
                elif phase <= 0.05 or phase >= 0.95:
                    stat, tag = "1st MINIMUM", "eclipse_primary"
                elif 0.45 <= phase <= 0.55:
                    stat, tag = "2nd MINIMUM", "eclipse_secondary"
                elif 0.20 <= phase <= 0.30:
                    stat, tag = "Quad 1", "quad1"
                elif 0.70 <= phase <= 0.80:
                    stat, tag = "Quad 2", "quad2"
                    
                events.append({
                    "time_str": dt_local.strftime("%H:%M"),
                    "star_name": s.name,
                    "phase": round(phase, 4),
                    "altitude": round(alt, 1),
                    "status": stat,
                    "tag": tag,
                    "dt_local": dt_local # Sıralama için geçici değer
                })
                
        # Saatlere göre kronolojik olarak sırala
        events.sort(key=lambda x: (x["dt_local"], x["star_name"]))
        for ev in events: 
            del ev["dt_local"]
            
        return events

    @staticmethod
    def calculate_nightly_altitudes(stars: List[Star], date_str: str):
        """Günlük Görünürlük Grafiği (Daily Visibility)"""
        # Grafik hesaplamaları için başlangıç UTC 15:00 
        start_time = datetime.strptime(date_str, "%Y-%m-%d").replace(hour=15, minute=0, second=0)
        times = [start_time + timedelta(minutes=i*30) for i in range(25)] 
        
        # Grafiğin X eksenine basılacak saatlere TSİ (+3) ekliyoruz
        time_labels = [(t + timedelta(hours=UTC_OFFSET)).strftime("%H:%M") for t in times]
        
        results = {}
        for s in stars:
            target = SkyCoord(ra=s.ra*u.deg, dec=s.dec*u.deg, frame='icrs')
            alts = [AstroCalcService.get_altitude(target, t) for t in times]
            results[s.name] = alts
            
        return time_labels, results

    @staticmethod
    def calculate_yearly_visibility(star: Star, year: int) -> Tuple[List[int], List[float]]:
        """Yıllık Görünürlük Grafiği (Yearly Visibility)"""
        months = range(1, 13)
        days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            days_in_month[1] = 29
        
        day_of_year = []
        altitudes_midnight = []
        target = SkyCoord(ra=star.ra*u.deg, dec=star.dec*u.deg, frame='icrs')
        
        cumulative_day = 0
        for month_idx, month in enumerate(months):
            for day in range(1, days_in_month[month_idx] + 1):
                cumulative_day += 1
                try:
                    # Yerel saat gece yarısı 00:00 (Ertesi Gün), UTC'de bir önceki günün saat 21:00'ine (UTC_OFFSET'e göre değişir) denk gelir.
                    dt = datetime(year, month, day, 24 - UTC_OFFSET, 0, 0)
                    astro_t = Time(dt)
                    frame = AltAz(obstime=astro_t, location=OBSERVER_LOC)
                    alt = target.transform_to(frame).alt.degree
                    
                    day_of_year.append(cumulative_day)
                    altitudes_midnight.append(alt)
                except Exception:
                    continue
        return day_of_year, altitudes_midnight