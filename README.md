
# 🥬 AI & ML Based Automated Standalone Vegetable Billing System

<p align="center">
  <strong>Computer Vision • Edge AI • Smart Weighing • Automated Billing</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/AI-YOLOv11-8A2BE2" alt="YOLOv11">
  <img src="https://img.shields.io/badge/Computer%20Vision-OpenCV-green?logo=opencv" alt="OpenCV">
  <img src="https://img.shields.io/badge/Database-MariaDB-003545?logo=mariadb" alt="MariaDB">
  <img src="https://img.shields.io/badge/Platform-Raspberry%20Pi%204-red?logo=raspberrypi" alt="Raspberry Pi">
</p>

---

## 📌 Project Overview

The **AI & ML Based Automated Standalone Vegetable Billing System** is a hardware-oriented academic project that combines vegetable detection, electronic weight measurement, database-based price retrieval, and automated bill generation.

The proposed system uses a camera and a YOLOv11-based detection model to identify supported vegetable categories. A Load Cell with an HX711 amplifier measures the vegetable's weight. The Raspberry Pi processes the information, retrieves the corresponding price from MariaDB, and generates billing information through a Tkinter interface.

**Project objective:** To develop an integrated, locally processed vegetable identification, weighing, and billing solution.

## 📸 Prototype and Implementation Evidence

The following images are intended to show the actual project prototype and interface. They should be added only when the corresponding image files are present in the repository.

<p align="center">
  <img src="docs/images/prototype-wide.jpg" width="85%" alt="Raspberry Pi vegetable billing prototype">
  <br>
  <em>Figure 1: Prototype setup</em>
</p>

<p align="center">
  <img src="docs/images/prototype-closeup.jpg" width="85%" alt="Vegetable weighing and billing interface">
  <br>
  <em>Figure 2: Weighing arrangement and billing interface</em>
</p>

## ⚙️ System Workflow

```mermaid
flowchart TD
    A([Customer places vegetable])
    B[Pi Camera captures image]
    C[Image processing using OpenCV]
    D[YOLOv11 vegetable detection]
    E[Identify vegetable category]
    F[Load Cell measures weight]
    G[HX711 processes sensor signal]
    H[Raspberry Pi processes inputs]
    I[Retrieve price from MariaDB]
    J[Calculate item amount]
    K[Display bill using Tkinter]
    L[Store transaction in MariaDB]
    M([Billing workflow complete])

    A --> B --> C --> D --> E
    A --> F --> G
    E --> H
    G --> H
    H --> I --> J --> K --> L --> M
```

### Billing Calculation

\[
\text{Item Amount} =
\text{Weight (kg)} \times \text{Price per kg}
\]

The invoice total is calculated by adding the amounts of the items included in the billing queue.

## 🧰 Technology Stack

| Category | Technology / Component | Purpose |
|---|---|---|
| Edge computing | Raspberry Pi 4 | Central processing and hardware integration |
| Image acquisition | Pi Camera | Capturing vegetable images |
| Object detection | YOLOv11 | Detecting vegetable categories |
| Image processing | OpenCV | Image acquisition and processing |
| Programming | Python | Application development |
| Weight measurement | Load Cell | Measuring vegetable weight |
| Sensor interface | HX711 | Converting the load-cell signal |
| Database | MariaDB | Product prices and transaction records |
| User interface | Tkinter | Displaying billing information |
| Hardware interface | Raspberry Pi GPIO | Connecting supported hardware components |

## 🔄 Main Functional Modules

| Module | Function |
|---|---|
| Image Acquisition | Captures vegetable images through the camera |
| Vegetable Detection | Identifies supported categories using YOLOv11 |
| Weight Measurement | Measures weight through the Load Cell and HX711 |
| Price Management | Retrieves the corresponding product price |
| Billing Calculation | Calculates the amount using weight and price |
| Billing Interface | Displays item and invoice information |
| Transaction Management | Stores transaction information in MariaDB |

## 📂 Repository Structure

The supplied source archive contains the following application modules.

```text
AI-ML-Automated-Vegetable-Billing-System/
│
├── README.md
├── vegetable_billing_project.zip
│
└── docs/
    └── images/
        ├── prototype-wide.jpg
        └── prototype-closeup.jpg
```

After extracting the source archive, the application modules are:

```text
app/
├── yolo_detect_module.py
├── calibrate_scale.py
├── prjui_modified.py
├── prjcode_modified.py
└── best.pt                 # Not included in supplied archive
```

| File | Description |
|---|---|
| `yolo_detect_module.py` | Camera capture and YOLO-based vegetable detection |
| `calibrate_scale.py` | HX711 initialization, tare and calibration helpers |
| `prjui_modified.py` | Tkinter interface and MariaDB operations |
| `prjcode_modified.py` | Application orchestration and invoice generation |
| `best.pt` | Trained model weights; must be supplied separately |

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/PappuBaraf/AI-ML-Automated-Vegetable-Billing-System.git

cd AI-ML-Automated-Vegetable-Billing-System
```

### 2. Extract the source code

```bash
unzip vegetable_billing_project.zip -d app

cd app
```

### 3. Create a Python environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

Install the versions compatible with your Raspberry Pi OS and source code.

```bash
pip install ultralytics opencv-python mariadb
```

Camera and HX711 libraries must also be installed according to the selected hardware and the imports used in the source files.

### 5. Configure MariaDB

Create the project database and a dedicated database user.

Example configuration:

```bash
export VEG_DB_HOST=localhost
export VEG_DB_USER=veg_user
export VEG_DB_PASSWORD='your-local-password'
export VEG_DB_NAME=vegetable_billing
```

Confirm that these variable names match the database configuration expected by the application code.

### 6. Add trained model weights

Place the trained YOLO model file at:

```text
app/best.pt
```

**Note:** The trained model weights are not included in the supplied source archive.

### 7. Check hardware configuration

- Verify camera connectivity and image capture.
- Check Load Cell and HX711 wiring.
- Confirm GPIO pin assignments.
- Calibrate the Load Cell using a known reference mass.
- Verify that model class names match the product names in the database.

### 8. Run the application

```bash
python prjcode_modified.py
```

The application should be tested on the target Raspberry Pi with the required hardware, model weights, database and libraries configured.

## 📊 Model Evaluation

The project includes model-analysis plots for examining training behavior and detection performance.

Evaluation artifacts may include:

- Training and validation loss curves
- Precision-confidence curve
- Recall-confidence curve
- F1-confidence curve
- Confusion matrix
- Class distribution
- Bounding-box distribution

These plots should be committed under `docs/results/` with clear filenames and the model/evaluation configuration.

**Important:** Publish numerical performance metrics only when they are supported by the actual evaluation output and the corresponding dataset split. The plots alone should not be used to claim production-level accuracy.

## 🧪 Testing and Validation Status

| Validation Area | Status |
|---|---|
| Python syntax compilation of supplied modules | Passed, as previously checked |
| YOLO model evaluation artifacts | Available in project materials |
| Raspberry Pi camera inference | Requires target-device verification |
| Load Cell calibration | Requires physical hardware verification |
| HX711 weight stability | Requires physical hardware verification |
| MariaDB connectivity | Requires integration testing |
| Tkinter billing workflow | Requires end-to-end testing |
| Complete automated billing | Requires end-to-end testing |

The behavioral workflow and architecture describe the intended system. Individual modules and hardware integrations must be tested before claiming complete implementation.

## ⚠️ Current Scope and Limitations

- The intended project scope covers 17 vegetable categories.
- Actual detection support depends on the classes present in the trained model.
- Detection performance can vary with lighting, image quality and vegetable appearance.
- Load Cell measurements depend on correct wiring and calibration.
- Raspberry Pi processing resources are limited compared with high-performance desktop systems.
- Multiple overlapping vegetables may require additional detection and handling logic.
- Database, sensor and camera integration must be verified on the target device.

## 🔮 Future Enhancements

- Improve vegetable detection across different lighting and background conditions.
- Extend and validate the trained model for all intended vegetable categories.
- Improve weighing stability and calibration procedures.
- Add automated test cases for billing calculations and invoice generation.
- Improve transaction reporting and product-price management.
- Explore digital payment integration and inventory analytics.

## 🎓 Academic Project Information

| Detail | Information |
|---|---|
| Project Title | AI & ML Based Automated Standalone Vegetable Billing System |
| Project Type | Major Project-I |
| Subject Code | CSP701 |
| Department | Computer Engineering (AI & ML) |
| Institute | FAMT, Ratnagiri |
| Academic Year | 2026–27 |
| Group Number | 16 |

## 👨‍💻 Author

**Pappu Baraf**

- GitHub: [@PappuBaraf](https://github.com/PappuBaraf)
- LinkedIn: [Pappu Baraf](https://www.linkedin.com/in/pappubarafaiml/)

---

<p align="center">
  <strong>AI-Based Vegetable Detection | Smart Weighing | Automated Billing</strong>
  <br>
  <em>Academic Major Project – 2026–27</em>
</p>
