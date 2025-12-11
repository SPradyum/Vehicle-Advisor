# 🚗 Intelligent Vehicle Buying Advisor  
### A Smart Multi-Category Recommendation System for Cars & Bikes (Python + CustomTkinter)

The **Intelligent Vehicle Buying Advisor** is a desktop application built using Python, CustomTkinter, and a rule-based + weighted scoring engine to help users choose the best vehicle based on their **budget, usage, fuel preference, body type, and priorities**.

Unlike generic comparison tools, this advisor evaluates vehicles using:
- Fit Score (%)
- 5-Year Total Ownership Cost
- Mileage suitability
- Maintenance cost projection
- Fuel type compatibility
- Body-type match
- User-defined priority (Mileage, Comfort, Power, Low Maintenance)

This makes it extremely practical for real-world buyers of **both Cars and Bikes**.

---

## ✨ Key Features

### 🔍 Smart Recommendation Engine  
- Computes a **Fit Score (0–100%)** for each vehicle.  
- Strict filtering ensures recommendations match:
  - Budget range  
  - Fuel preferences  
  - Body type preferences  
  - Usage type (City / Highway / Mixed)

### 🧮 Ownership Cost Calculator (5-Year)  
Automatically calculates:
- Fuel or electricity cost  
- Maintenance expenses  
- Insurance  
- Depreciation  

### 💡 Supports Both Cars & Bikes  
The dataset includes:
- Hatchbacks  
- Sedans  
- SUVs  
- EVs  
- Commuter bikes  
- Sports bikes  

Missing body-type values for bikes are auto-corrected to show **"Bike"**, not `N/A`.

### 🎨 Modern UI (CustomTkinter)  
- Dark theme  
- Accent colors  
- Table with separators  
- Alternate row shading  
- Smooth layout and professional styling

### 🧠 Weighted Scoring System  
User can choose what matters most:
- Mileage  
- Comfort  
- Power  
- Low Maintenance  

The scoring engine dynamically adjusts weights accordingly.

---

## 🚀 How to Run

Install dependencies:
```bash
pip install customtkinter
```
---
## 📊 Output Example (Table Format)

| Rank | Vehicle Name              | Score % | Price (L)   | Fuel           | Body      | 5Y Cost (L) |
|------|---------------------------|---------|-------------|----------------|-----------|-------------|
| 1    | Tata Altroz               | 91%     | 7.0–10.5    | Petrol, Diesel | Hatchback | 10.83       |
| 2    | Hyundai i20               | 90.7%   | 7.0–11.0    | Petrol         | Hatchback | 11.27       |
| 3    | Royal Enfield Classic 350 | 90%     | 1.9–2.4     | Petrol         | Bike      | 4.11        |

---
## 🧠 Why This Project?

Buying a vehicle is complex, involving cost, mileage, preferences, and long-term planning.
This project simplifies the decision by computing a data-driven recommendation.

It is suitable for:

- Python learners
- Data science beginners
- UI/UX enhancement practice
- Automobile enthusiasts
- Portfolio projects for developers

---
## 📌 Future Enhancements

- Add sorting buttons (Sort by Score, Price, Cost)
- Add comparison window (Vehicle vs Vehicle)
- Add image previews for cars & bikes
- Export results to PDF
- Add search & filter toolbar
---
⭐ If you like this project, give it a star on GitHub!
