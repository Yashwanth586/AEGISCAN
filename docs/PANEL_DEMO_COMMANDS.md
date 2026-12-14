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

## 9. Final Software Verification

```powershell
python -m pytest -v tests
git diff --check
```

## 7. Launch Streamlit Dashboard

```powershell
python -m streamlit run .\src\week11_dashboard.py
```

Dashboard URL:

http://localhost:8501


Previously verified test result: **66 passed, 0 failed**.

---

