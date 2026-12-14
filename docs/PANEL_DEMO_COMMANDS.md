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

## 3. Battery Graphs

```powershell
python .\src\battery_visualization.py
Get-ChildItem .\data -Filter *.png
```

Open a generated graph:

```powershell
Invoke-Item ".\data\YOUR_GRAPH_FILENAME.png"
```

Replace the filename with an actual PNG filename.

## 4. CAN Communication

```powershell
python .\src\can_bms_generator.py
python .\src\can_decoder.py
```

## 5. Cybersecurity Demonstration

```powershell
python .\src\can_security_simulation.py
python .\src\can_security_detection.py
python .\src\aegiscan_detection_engine.py
```

## 6. Full Pipeline Integration

```powershell
python .\src\week11_integration.py
```

Pipeline:

Battery Simulation → BMS → CAN Generation → CAN Decoding → Security Detection → CSV Outputs → Dashboard

## 7. Launch Streamlit Dashboard

```powershell
python -m streamlit run .\src\week11_dashboard.py
```

Dashboard URL:

http://localhost:8501

Keep the terminal running while presenting.

Stop dashboard:

```text
Ctrl + C
```

## 8. Week 10 Analysis (Optional)

```powershell
python .\src\week10_feature_engineering.py
python .\src\week10_statistical_analysis.py
python .\src\week10_ml_experiment.py
python .\src\week10_detection_comparison.py
```

## 9. Complete Graph Generation and Opening Commands

Run these commands from the project root: `E:\\AEGISCAN\\AEGISCAN`.

### Battery visualization graphs

Generate the battery graphs:

```powershell
python .\src\battery_visualization.py
```

List generated PNG files to see the exact output filenames:

```powershell
Get-ChildItem .\data -Filter *.png
```

### CAN analysis graphs

Generate CAN frequency analysis:

```powershell
python .\src\can_frequency_analysis.py
```

Generate CAN timing analysis:

```powershell
python .\src\can_timing_analysis.py
```

### Week 10 statistical graphs

Generate the statistical analysis graphs:

```powershell
python .\src\week10_statistical_analysis.py
```

Open the generated graphs:

```powershell
start .\data\week10_traffic_distribution.png
start .\data\week10_frequency_comparison.png
start .\data\week10_interarrival_comparison.png
start .\data\week10_attack_distribution.png
```

### Week 10 machine-learning confusion matrix

Generate the confusion matrix:

```powershell
python .\src\week10_ml_experiment.py
```

Open it:

```powershell
start .\data\week10_ml_confusion_matrix.png
```

### Week 10 detection comparison graphs

Generate the comparison graphs:

```powershell
python .\src\week10_detection_comparison.py
```

Open them:

```powershell
start .\data\week10_detection_comparison.png
start .\data\week10_comparison_confusion_matrix.png
```

### Week 11 dashboard graphs

Launch the dashboard to view the integrated visualizations:

```powershell
streamlit run .\src\week11_dashboard.py
```

Dashboard URL: `http://localhost:8501`

Keep the terminal running while presenting. Stop the dashboard with `Ctrl + C`.

**Note:** The PNG paths above are the filenames supplied for the Week 10 graphs. If PowerShell reports that a file cannot be found, list the actual PNG files with `Get-ChildItem .\data -Filter *.png` and use the filename that exists. The battery and CAN graph output filenames are not specified here, so inspect the generated PNG list rather than assuming their names.

---

## 10. Final Software Verification

```powershell
python -m pytest -v tests
git diff --check
```

Previously verified test result: **66 passed, 0 failed**.

---
