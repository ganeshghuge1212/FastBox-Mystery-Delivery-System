FastBox Mystery Delivery System

Description:
This project simulates one day of delivery operations for FastBox.

Features:
- Reads and parses JSON input
- Calculates Euclidean distance
- Assigns packages to nearest agents
- Simulates package delivery
- Calculates total distance traveled
- Calculates agent efficiency
- Identifies best performing agent
- Generates report.json

Assumptions:
1. If two agents are at the same distance,
   the first available agent is selected.

2. Agent position remains unchanged after delivery.

3. Efficiency =
   total_distance / packages_delivered

4. All packages are delivered successfully.

Files:
- main.py → Main program
- data.json → Input data
- report.json → Generated output report