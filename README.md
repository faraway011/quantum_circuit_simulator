# Quantum Circuit Simulation
## Overview:
This project implements a basic quantum circuit simulator using Python and NumPy.

The simulator can:
1. Represent quantum states using state vectors
2. Apply quantum gates (Pauli-X, Hadamard, and CNOT)
3. Generate a Bell State
4. Calculate measurement probabilities
5. Simulate quantum measurements
6. Analyze performance using KPI metrics

This project was developed as part of the Phoenix Association IT Team Quantum Induction Task.
## Software Used
1. Python
2. NumPy
## Files
### quantum.py
Contains:
1. State representation
2. Quantum gate implementation
3. Bell State generation
4. Probability calculations
5. Measurement simulation

### kpi_analysis.py
Contains analysis of:
1. Execution time
2. Memory usage
3. State vector size
4. Qubit scaling

## How to Run
Install NumPy:
pip install numpy

Run the simulator:
python quantum.py

Run KPI analysis:
python kpi_analysis.py

## Example Result
Bell State output:

P(00) = 50%

P(01) = 0%

P(10) = 0%

P(11) = 50%

This corresponds to the Bell State: (|00> + |11>)/√2
## Author
Faria Faiz

Phoenix Association IT Team Induction Task
