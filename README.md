# AD-HTC Fuel-Enhanced Gas Cycle Simulator
## Thermodynamic Visualization Tool

This project presents an interactive thermodynamic simulator for analysing an AD-HTC Fuel-Enhanced Gas Cycle integrated with an HTC Steam Cycle.  
The system provides a graphical user interface (UI/UX) that allows users to input operating parameters, compute state properties, and visualise the cycle performance using engineering plots.

The application was developed in Python using Streamlit for the frontend and Matplotlib for plotting.

---

## Project Objectives

The application is designed to:

• Model a fuel-enhanced gas (Brayton-type) cycle  
• Model an HTC steam power cycle  
• Accept user-defined thermodynamic inputs  
• Automatically compute work and heat transfer  
• Plot thermodynamic diagrams  
• Display state tables  
• Allow export of plots and reports  

---

## Features

✔ Interactive UI/UX  
✔ Parameter input sidebar  
✔ One-click "Analyze Cycle" button  
✔ h–s diagram (steam cycle)  
✔ T–Ĥ diagram (gas cycle)  
✔ Automatic state property tables  
✔ Downloadable plots  
✔ Downloadable text report  

---

## Theory Summary

### Gas Cycle (Brayton type)

Processes:
1 → 2  Compression  
2 → 3  Heat addition  
3 → 4  Expansion  
4 → 1  Heat rejection  

Net work:

W_net = W_turbine − W_compressor

---

### HTC Steam Cycle

Turbine work:

W_steam = h₁ − h₂

Visualisation:

• h–s diagram shows expansion  
• Enthalpy drop represents work output  

---

## Installation

### Step 1 – Install Python
Install Python 3.10 or higher from:
https://www.python.org

---

### Step 2 – Install required libraries

Run:

python -m pip install streamlit matplotlib numpy pandas

---

## How to Run

IMPORTANT: Do NOT use `python filename.py`

Use:

python -m streamlit run ad_htc_cycle.py

A browser window will automatically open at:

http://localhost:8501

---

## How to Use

1. Enter gas cycle parameters  
2. Enter steam cycle properties  
3. Click **Analyze Cycle**  
4. View:
   • Plots  
   • Tables  
   • Calculated results  
5. Download images or report  

---

## Project Structure




---

## Example Outputs

• h–s diagram  
• T–Ĥ diagram  
• State property table  
• Net work output  

---

## Applications

This simulator can be used for:

• Thermodynamics coursework  
• Cycle analysis studies  
• Teaching demonstrations  
• Power plant design understanding  

---

## Author

Name: Timilehin Ogunkoya  
Course: Thermodynamics  
Assignment: Visualization of AD-HTC Fuel-Enhanced Gas Cycle  

---

## License

Academic/educational use only.