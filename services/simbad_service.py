import threading
from typing import Callable
from astropy.coordinates import SkyCoord
import warnings
warnings.filterwarnings('ignore')

class SimbadService:
    @staticmethod
    def fetch_coordinates_async(star_name: str, 
                                callback_success: Callable[[float, float], None], 
                                callback_error: Callable[[str], None]) -> None:
        def worker():
            try:
                coords = SkyCoord.from_name(star_name)
                callback_success(coords.ra.degree, coords.dec.degree)
            except Exception as e:
                err_msg = str(e)
                if "Name could not be resolved" in err_msg:
                    callback_error(f"'{star_name}' not found in Simbad.")
                else:
                    callback_error(f"Simbad Error: {err_msg}")
        
        threading.Thread(target=worker, daemon=True).start()