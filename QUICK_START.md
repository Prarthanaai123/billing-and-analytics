# 🚀 Quick Start Guide

## For Complete Beginners

### Step 1: Install Python
1. Download Python from https://www.python.org/downloads/
2. During installation, **CHECK** "Add Python to PATH"
3. Click "Install Now"

### Step 2: Open PowerShell
1. Press `Windows Key + X`
2. Select "Windows PowerShell" or "Terminal"
3. Type: `cd C:\projects`
4. Press Enter

### Step 3: Install Packages
Copy and paste this command, then press Enter:

```powershell
pip install streamlit pandas numpy matplotlib prophet mlxtend scikit-learn plotly seaborn flask flask-cors
```

Wait for installation to complete (may take 2-5 minutes).

### Step 4: Generate Data
Copy and paste this command:

```powershell
python data/generate_data.py
```

Wait for it to finish. You should see:
```
[SUCCESS] All datasets generated successfully!
```

### Step 5: Run the Dashboard
Copy and paste this command:

```powershell
streamlit run dashboard/dashboard.py
```

### Step 6: Open in Browser
1. Your browser should open automatically
2. If not, open your browser and go to: **http://localhost:8501**
3. You should see the Smart Supermarket Dashboard!

---

## 🎯 What to Do Next?

### Use the Streamlit Dashboard:
- Click on different pages in the sidebar
- Try "Sales Forecasting" to see predictions
- Try "Market Basket Analysis" to find product associations
- Try "Customer Segmentation" to group customers

### Use the Billing System:
1. Open a **NEW** PowerShell window
2. Run: `python backend/app.py`
3. Keep that window open
4. Open `frontend/index.html` in your browser
5. Search for products and add them to cart
6. Generate an invoice!

---

## ❓ Common Issues

**"streamlit is not recognized"**
→ Run: `pip install streamlit`

**"python is not recognized"**
→ Python is not installed or not in PATH. Reinstall Python and check "Add to PATH"

**Port 8501 already in use**
→ Close other Streamlit apps or use: `streamlit run dashboard/dashboard.py --server.port 8502`

**Cannot find data files**
→ Run: `python data/generate_data.py` again

---

## 📞 Need Help?

Check the main **README.md** file for detailed instructions!

