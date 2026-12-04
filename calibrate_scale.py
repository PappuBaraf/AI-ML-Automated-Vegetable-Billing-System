"""
HX711 load-cell wrapper for Raspberry Pi GPIO.
IMPORTANT: Set GPIO pins and calibration factor for your own wiring/load cell.
Requires an HX711 Python library compatible with your installation.
"""
import time
from statistics import median

# BCM GPIO numbering. Change these to match your actual wiring.
DT_PIN = 5
SCK_PIN = 6

class Scale:
    def __init__(self, dt_pin=DT_PIN, sck_pin=SCK_PIN, reference_weight_kg=0.5):
        try:
            from hx711 import HX711
        except ImportError as exc:
            raise RuntimeError(
                "HX711 library not installed. Install a library compatible with "
                "your HX711 module and adapt the API below if necessary."
            ) from exc

        self.dt_pin = dt_pin
        self.sck_pin = sck_pin
        self.hx = HX711(dout_pin=dt_pin, pd_sck_pin=sck_pin)
        self.reference_weight_kg = reference_weight_kg
        self.calibration_factor = None

        # APIs vary among HX711 packages. This implementation targets packages
        # exposing reset(), tare(), get_raw_data_mean() and get_weight().
        if hasattr(self.hx, "reset"):
            self.hx.reset()
        if hasattr(self.hx, "tare"):
            self.hx.tare()

    def calibrate(self, known_weight_kg):
        """Place a known mass on the tared scale and compute a factor."""
        if known_weight_kg <= 0:
            raise ValueError("Known weight must be greater than zero")
        if not hasattr(self.hx, "get_raw_data_mean"):
            raise RuntimeError(
                "Your HX711 library does not expose get_raw_data_mean(); "
                "adapt Scale.calibrate() to your installed library API."
            )
        raw = self.hx.get_raw_data_mean(20)
        if raw is None:
            raise RuntimeError("Could not obtain raw HX711 readings")
        # With this common HX711 API, get_weight() divides raw delta by reference_unit.
        # Calibration sign can differ by wiring/library. Verify using a known mass.
        self.calibration_factor = float(raw) / float(known_weight_kg)
        if hasattr(self.hx, "set_reference_unit"):
            self.hx.set_reference_unit(self.calibration_factor)
        else:
            # Some libraries use set_reference_unit; others use set_scale.
            if hasattr(self.hx, "set_scale"):
                self.hx.set_scale(self.calibration_factor)
            else:
                raise RuntimeError("Unsupported HX711 calibration API")

        if hasattr(self.hx, "tare"):
            self.hx.tare()
        return self.calibration_factor

    def tare(self):
        if hasattr(self.hx, "tare"):
            self.hx.tare()
        else:
            raise RuntimeError("HX711 library does not expose tare()")

    def get_stable_weight_kg(self, samples=7, delay=0.15, tolerance_kg=0.015,
                             timeout_seconds=8):
        """
        Return median of a stable group of readings, in kg.
        The installed library's get_weight() unit depends on calibration.
        Calibrate using a known mass measured in kg for kg output.
        """
        if self.calibration_factor is None:
            raise RuntimeError("Calibrate the scale before weighing")
        deadline = time.time() + timeout_seconds
        readings = []
        while time.time() < deadline:
            if not hasattr(self.hx, "get_weight"):
                raise RuntimeError("HX711 library does not expose get_weight()")
            value = self.hx.get_weight(3)
            try:
                value = float(value)
            except (TypeError, ValueError):
                time.sleep(delay)
                continue
            readings.append(value)
            if len(readings) > samples:
                readings.pop(0)
            if len(readings) == samples and max(readings) - min(readings) <= tolerance_kg:
                return max(0.0, median(readings))
            time.sleep(delay)
        raise TimeoutError(
            "Scale readings did not stabilize. Check the platform, wiring and calibration."
        )

    def close(self):
        """Release GPIO resources if supported by the installed library."""
        try:
            import RPi.GPIO as GPIO
            GPIO.cleanup([self.dt_pin, self.sck_pin])
        except Exception:
            pass


def init_scale(dt_pin=DT_PIN, sck_pin=SCK_PIN):
    """Create and tare a scale object. Calibration must be done with a known mass."""
    scale = Scale(dt_pin=dt_pin, sck_pin=sck_pin)
    return scale


if __name__ == "__main__":
    scale = init_scale()
    try:
        input("Remove everything from the platform, then press Enter to tare...")
        scale.tare()
        known = float(input("Enter the known calibration mass in kg (e.g. 0.500): "))
        input("Place that known mass on the platform, then press Enter...")
        factor = scale.calibrate(known)
        print("Calibration factor:", factor)
        input("Remove the mass and place an item on the scale; press Enter...")
        print("Weight (kg):", scale.get_stable_weight_kg())
    finally:
        scale.close()
