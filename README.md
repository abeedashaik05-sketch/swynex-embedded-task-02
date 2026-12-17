# SWYNEX – Firmware Simulation
## Project Description
This project simulates firmware behaviour for a sensor monitoring system using Python.
The program reads sensor data from a CSV file, compares sensor values with predefined thresholds, and generates simulation results.
## Project Files
- firmware_simulator.py – Main simulation program.
- firmware_simulator_backup.py – Backup of the original simulator.
- Practice Data.csv – Input sensor data.
- mock-input.json – Mock input data.
- simulation_output.csv – Generated simulation results.
- DECISIONS_AND_LIMITATIONS.txt – Design assumptions and limitations.
## Requirements
- Python 3.x
- CSV input file
## How to Run
1. Open Command Prompt.
2. Navigate to the project working directory.
3. Run:
```bash
python firmware_simulator.py
```
## Simulation Logic
- Value greater than threshold: ALERT
- Value less than or equal to threshold: NORMAL
## Validation and Evidence

Three validation cases were checked using the generated `simulation_output.csv` file.

| Case | Input Value | Threshold | Expected Result | Observed Result | Status |
|---|---:|---:|---|---|---|
| 1 | 42 | 60 | NORMAL | NORMAL | PASS |
| 2 | 14 | 57 | NORMAL | NORMAL | PASS |
| 3 | 71 | 56 | ALERT | ALERT | PASS |

All three validation cases produced the expected threshold states.

Evidence screenshots are available in the `03_evidence` folder.
## Results
- Total records processed: 24
- Valid records: 24
- Output file: simulation_output.csv
## Limitations
This is a software-based simulation using synthetic practice data. No physical sensors or microcontroller hardware were connected.
## Conclusion
The firmware simulator successfully processed the practice sensor records and generated threshold-based simulation results.
