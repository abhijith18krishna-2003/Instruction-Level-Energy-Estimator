# Instruction-Level Power and Energy Estimator

## Project Domain
Domain E – Multicore, GPU and Performance Architecture.

## Project Overview
The Instruction-Level Power and Energy Estimator is a Python-based simulation project designed to estimate relative energy consumption based on instruction counts and configurable energy costs.

The project calculates energy consumption for different instruction categories and provides graphical representations of the results.

## Objectives
- Estimate energy consumption based on instruction counts.
- Assign configurable energy costs to different instruction categories.
- Calculate total energy consumption.
- Generate energy breakdown reports.
- Compare different workloads.

## Instruction Categories

| Instruction Type | Energy Cost |
|---|---:|
| Arithmetic | 2 units |
| Logical | 1 unit |
| Memory | 5 units |
| Branch | 3 units |

## Technologies Used
- Python 3
- Visual Studio Code
- Matplotlib

## Features
- Instruction workload input.
- Energy cost table.
- Automatic energy calculation.
- Energy breakdown report.
- Energy percentage calculation.
- Bar chart visualization.
- Pie chart visualization.
- Low, Medium and High workload comparison.

## Installation

Install the required library:

`pip install -r requirements.txt`

## Execution

Run the following command:

`python main.py`

## Energy Calculation Formula

Total Energy = Instruction Count × Energy Cost

The total energy is calculated by adding the energy consumption of all instruction categories.

## Testing
Five test cases were performed to verify the correctness of the simulation, including zero workload, individual instruction categories and mixed workloads.

## Limitations
- Uses illustrative relative energy costs.
- Does not measure actual processor power consumption.
- Does not directly simulate physical multicore or GPU hardware.
- Does not model voltage, clock frequency or cache behaviour.

## Conclusion
The project demonstrates how instruction counts and different operation costs can be used to estimate relative processor energy consumption through a Python-based simulation.