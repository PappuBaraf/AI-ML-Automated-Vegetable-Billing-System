# AI & ML Vegetable Billing System — reference implementation

## Files
- `yolo_detect_module.py`: YOLO + camera capture, returns detected class name.
- `calibrate_scale.py`: HX711 wrapper, tare, calibration, stable weight.
- `prjui_modified.py`: Tkinter GUI, MariaDB schema, price lookup/update, sale storage.
- `prjcode_modified.py`: coordinates scan → weigh → price → invoice.

## Important hardware/software notes
This is a reference implementation, not hardware-verified on your Raspberry Pi.
HX711 Python packages have different APIs; you may need to adapt the constructor and
methods in `calibrate_scale.py` to the package installed on your Pi.
Check `DT_PIN` and `SCK_PIN` against your actual BCM wiring.
Calibration must be performed with a known mass and verified with multiple known weights.
The YOLO weights file `best.pt` must be placed beside these Python files, or pass a different path.
The model's class names must match the vegetable names in the `VegetableRate` table.

## Setup (Raspberry Pi)
1. Create/activate a Python virtual environment appropriate for Raspberry Pi OS.
2. Install the compatible packages for your OS and Python:
   - `ultralytics`
   - `opencv-python` (or Raspberry Pi OS's OpenCV package)
   - `mariadb`
   - `picamera2` (normally installed through Raspberry Pi OS packages)
   - an HX711 library compatible with your hardware
3. Create the database and a dedicated DB user. Example SQL (run as a MariaDB administrator):
   ```sql
   CREATE DATABASE vegetable_billing;
   CREATE USER 'veg_user'@'localhost' IDENTIFIED BY 'CHANGE_THIS_PASSWORD';
   GRANT SELECT, INSERT, UPDATE, CREATE ON vegetable_billing.* TO 'veg_user'@'localhost';
   FLUSH PRIVILEGES;
   ```
4. Set credentials as environment variables:
   ```bash
   export VEG_DB_HOST=localhost
   export VEG_DB_USER=veg_user
   export VEG_DB_PASSWORD='CHANGE_THIS_PASSWORD'
   export VEG_DB_NAME=vegetable_billing
   ```
5. Copy your trained model weights to `best.pt` in this directory.
6. Add the correct vegetable prices through the GUI's Admin button.
7. Check the model's `model.names` class names and ensure database names match exactly.
8. Confirm GPIO pin assignments and calibrate the scale using a known mass.
9. Run:
   ```bash
   python prjcode_modified.py
   ```

## Workflow caveats
- Press `q` in the OpenCV camera window to cancel detection.
- After detection, this sample asks for Enter in the terminal before reading the scale.
- The sale and sale items are committed in a MariaDB transaction. The text invoice is written after database save.
- The sample does not include admin authentication, tax handling, refunds, payment processing, or certified commercial-scale compliance.
- Do not use for real billing until the camera, model, scale, database and entire workflow have been tested.
