import threading
from typing import Callable, Optional
import numpy as np
from astroquery.vizier import Vizier
import warnings
warnings.filterwarnings('ignore')

class VSXService:
    @staticmethod
    def fetch_data_async(star_name: str, 
                         callback_success: Callable[[float, Optional[float], str], None], 
                         callback_error: Callable[[str], None]) -> None:
        def worker():
            period = None
            epoch = None
            source_used = ""
            errors = []

            try:
                v_vsx = Vizier(columns=['Name', 'Period', 'P1', 'Epoch'], catalog="B/vsx")
                result_vsx = v_vsx.query_object(star_name)
                
                if result_vsx and len(result_vsx) > 0:
                    data = result_vsx[0][0]
                    if 'Period' in data.columns and not np.ma.is_masked(data['Period']): period = float(data['Period'])
                    elif 'P1' in data.columns and not np.ma.is_masked(data['P1']): period = float(data['P1'])
                    if 'Epoch' in data.columns and not np.ma.is_masked(data['Epoch']): epoch = float(data['Epoch'])
                    if period: source_used = "VSX"
            except Exception as e:
                errors.append(f"VSX Error: {str(e)}")

            if period is None:
                try:
                    v_gcvs = Vizier(columns=['Period', 'Epoch'], catalog="B/gcvs")
                    result_gcvs = v_gcvs.query_object(star_name)
                    if result_gcvs and len(result_gcvs) > 0:
                        data = result_gcvs[0][0]
                        if 'Period' in data.columns and not np.ma.is_masked(data['Period']): period = float(data['Period'])
                        if 'Epoch' in data.columns and not np.ma.is_masked(data['Epoch']): epoch = float(data['Epoch'])
                        if period: source_used = "GCVS"
                except Exception as e:
                    errors.append(f"GCVS Error: {str(e)}")

            if period:
                if epoch is not None:
                    s_epoch = str(epoch)
                    parts = s_epoch.split('.')
                    if len(parts[0]) == 5:
                        try: epoch = float("24" + s_epoch)
                        except: pass
                callback_success(period, epoch, source_used)
            else:
                callback_error(f"Data not found for '{star_name}'.\n\n" + "\n".join(errors))

        threading.Thread(target=worker, daemon=True).start()