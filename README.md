# 🏥 Hospitals in India - Data Analysis

This repository contains a dataset of hospitals across India with details such as:
- City, State, District
- Population Density
- Geographic Coordinates (Latitude & Longitude)
- Ratings and Number of Reviews

The project demonstrates how to:
1. **Load and explore hospital data** using Pandas.
2. **Perform analysis** (top-rated hospitals, average ratings by state, most reviewed hospitals).
3. **Export results to Excel** with formatting using `xlsxwriter`.

---

## 📂 Dataset
The dataset includes hospitals from multiple states such as Andhra Pradesh, Assam, Bihar, Delhi, and more.  
Each record contains:
- `id` – Hospital identifier  
- `City`, `State`, `District`  
- `Density` – Population density of the district  
- `Latitude`, `Longitude` – Coordinates for mapping  
- `Rating` – Average rating (1–5 scale)  
- `Number of Reviews` – Count of user reviews  

---

## ⚙️ Installation
Clone the repository and install dependencies:

```bash
git clone https://github.com/your-username/hospitals-india.git
cd hospitals-india
pip install -r requirements.txt
