# AEGISCAN – Panel Demonstration Commands

**Project:** Automotive Embedded Guardian & Intelligent CAN Security Analytics  
**Purpose:** Commands for demonstrating AEGISCAN to panel members.

---

## 1. Initial Setup

```powershell
cd E:\AEGISCAN\AEGISCAN
.\.venv\Scripts\Activate.ps1
python --version
```

## 2. Battery Simulation and BMS

```powershell
python .\src\battery_simulation.py
python .\src\bms_model.py
```

## 3. CAN Communication

```powershell
python .\src\can_bms_generator.py
python .\src\can_decoder.py
```

## 4. Cybersecurity Demonstration

```powershell
python .\src\can_security_simulation.py
python .\src\can_security_detection.py
python .\src\aegiscan_detection_engine.py
```

## 5. Full Pipeline Integration

```powershell
python .\src\week11_integration.py
```

Pipeline:

Battery Simulation → BMS → CAN Generation → CAN Decoding → Security Detection → CSV Outputs → Dashboard

## 6. Launch Streamlit Dashboard

```powershell
python -m streamlit run .\src\week11_dashboard.py
```

Dashboard URL: http://localhost:8501

Keep the terminal running while presenting. Stop the dashboard with `Ctrl + C`.

## 7. Week 10 Analysis (Optional)

```powershell
python .\src\week10_feature_engineering.py
python .\src\week10_statistical_analysis.py
python .\src\week10_ml_experiment.py
python .\src\week10_detection_comparison.py
```

## 8. Graphs

All graph-generation commands are grouped in this section. The PNG files are collected in the project-root `Photos` folder.

### 8.1 Create the Photos folder

Run from the project root:

```powershell
New-Item -ItemType Directory -Force -Path .\Photos
```

### 8.2 Generate battery graphs

```powershell
python .\src\battery_visualization.py
```

### 8.3 Generate CAN graphs

```powershell
python .\src\can_frequency_analysis.py
python .\src\can_timing_analysis.py
```

### 8.4 Generate Week 10 statistical graphs

```powershell
python .\src\week10_statistical_analysis.py
```

### 8.5 Generate Week 10 machine-learning confusion matrix

```powershell
python .\src\week10_ml_experiment.py
```

### 8.6 Generate Week 10 detection comparison graphs

```powershell
python .\src\week10_detection_comparison.py
```

### 8.7 Copy generated PNG files into Photos

The graph scripts may save their PNG files under `data`. Copy the generated PNG files into `Photos` after running the graph scripts:

```powershell
Copy-Item .\data\*.png .\Photos\ -Force
```

Check which images are in the folder:

```powershell
Get-ChildItem .\Photos -Filter *.png
```

Open the Photos folder:

```powershell
explorer .\Photos
```

**Note:** This copies PNGs found directly inside `data`; it does not delete the originals. If a graph script saves images to a different folder, copy those PNGs into `Photos` as well. The Streamlit dashboard displays its visualizations while running; this command does not export dashboard charts as PNG files.

## 9. Final Software Verification

```powershell
python -m pytest -v tests
git diff --check
```

Previously verified test result: **66 passed, 0 failed**.

---
