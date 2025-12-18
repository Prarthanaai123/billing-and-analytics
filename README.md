# 🛒 Smart Supermarket Billing & Analytics System

A comprehensive supermarket management system with billing, analytics, and machine learning capabilities. Built with Python, Flask, Streamlit, and modern web technologies.

---

## 📋 Table of Contents

1. [Features](#features)
2. [Technology Stack](#technology-stack)
3. [Installation Guide](#installation-guide)
4. [Running the Application](#running-the-application)
5. [Project Structure](#project-structure)
6. [Usage Instructions](#usage-instructions)
7. [Troubleshooting](#troubleshooting)

---

## ✨ Features

### 🎯 Core Features
- **Billing System**: Complete POS system with cart, GST calculation, and invoice generation
- **Admin Dashboard**: Real-time analytics and transaction monitoring
- **Sales Forecasting**: ARIMA/Prophet-based sales predictions
- **Market Basket Analysis**: Apriori algorithm for product associations
- **Customer Segmentation**: K-Means clustering for customer groups
- **Inventory Demand**: Regression-based demand prediction
- **Fraud Analytics**: Isolation Forest for anomaly detection
- **Reports**: Comprehensive sales, product, and inventory reports

### 🎨 Design
- **Theme**: Professional green and white color scheme
- **Responsive**: Works on desktop, tablet, and mobile devices
- **Modern UI**: Bootstrap 5 with custom styling

---

## 🛠 Technology Stack

### Backend
- **Python 3.8+**
- **Flask**: RESTful API server
- **MySQL**: Database (optional, CSV mode available)

### Frontend
- **HTML5, CSS3, JavaScript**
- **Bootstrap 5**: Responsive UI framework
- **Chart.js**: Data visualization

### Analytics Dashboard
- **Streamlit**: Multi-page analytics dashboard
- **Plotly**: Interactive charts and graphs

### Machine Learning
- **ARIMA/Prophet**: Time series forecasting
- **Apriori**: Market basket analysis
- **K-Means**: Customer segmentation
- **Linear Regression**: Demand prediction
- **Isolation Forest**: Fraud detection

---

## 📦 Installation Guide

### Prerequisites

1. **Python 3.8 or higher**
   - Download from [python.org](https://www.python.org/downloads/)
   - During installation, check "Add Python to PATH"

2. **Verify Python Installation**
   ```powershell
   python --version
   ```
   Should show: `Python 3.x.x`

### Step 1: Navigate to Project Folder

Open **PowerShell** or **CMD** and navigate to the project folder:

```powershell
cd C:\projects
```

### Step 2: Install Python Dependencies

Install all required packages:

```powershell
pip install -r requirements.txt
```

**If you get errors, try:**
```powershell
python -m pip install -r requirements.txt
```

**Or install Streamlit separately:**
```powershell
pip install streamlit pandas numpy matplotlib prophet mlxtend scikit-learn plotly seaborn flask flask-cors
```

### Step 3: Generate Sample Data

The system needs CSV data files. Generate them by running:

```powershell
python data/generate_data.py
```

This will create:
- `data/products.csv` (542 products)
- `data/customers.csv` (5,000 customers)
- `data/sales.csv` (72,000+ sales records)
- `data/transactions.csv` (104,000+ transactions)
- `data/inventory.csv` (542 inventory records)

**Expected output:**
```
[OK] Generated products.csv with 542 products
[OK] Generated customers.csv with 5000 customers
[OK] Generated sales.csv with 72020 sales records
[OK] Generated transactions.csv with 104853 transactions
[OK] Generated inventory.csv with 542 inventory records

[SUCCESS] All datasets generated successfully!
```

---

## 🚀 Running the Application

You have **three ways** to use the system:

### Option 1: Streamlit Dashboard (Recommended for Analytics)

The Streamlit dashboard provides all analytics features in one place.

1. **Open PowerShell/CMD** in the project folder:
   ```powershell
   cd C:\projects
   ```

2. **Run the Streamlit dashboard:**
   ```powershell
   streamlit run dashboard/dashboard.py
   ```

3. **Open in Browser:**
   - The terminal will show: `You can now view your Streamlit app in your browser.`
   - **URL**: **http://localhost:8501**
   - The browser should open automatically
   - If not, copy the URL from the terminal and paste it in your browser

4. **Navigate the Dashboard:**
   - Use the sidebar menu to switch between pages:
     - Dashboard
     - Billing
     - Sales Forecasting
     - Market Basket Analysis
     - Customer Segmentation
     - Inventory Demand
     - Fraud Analytics
     - Reports
     - Settings

### Option 2: Flask Backend + Frontend (For Billing)

For the billing system and admin dashboard:

1. **Start the Backend Server:**
   
   Open a **new PowerShell/CMD window** and run:
   ```powershell
   cd C:\projects
   python backend/app.py
   ```
   
   You should see:
   ```
   ==================================================
   🛒 Smart Supermarket Backend API
   ==================================================
   Running on http://127.0.0.1:5000
   Press CTRL+C to stop
   ==================================================
   ```
   
   **Keep this window open!** The server must be running.

2. **Open the Frontend:**
   
   **Method A: Direct File Open**
   - Navigate to `C:\projects\frontend\`
   - Double-click `index.html`
   - It will open in your default browser

   **Method B: Using Live Server (Recommended)**
   - If using VS Code, install the "Live Server" extension
   - Right-click on `index.html` → "Open with Live Server"
   - Or use any local web server

3. **Access the Billing System:**
   - The billing page will load at: `file:///C:/projects/frontend/index.html`
   - Or if using Live Server: `http://127.0.0.1:5500` (or similar)

4. **Access Admin Dashboard:**
   - Click "Admin Dashboard" in the navigation
   - Or open `admin.html` directly

### Option 3: Run Both Simultaneously

For full functionality, run both:

1. **Terminal 1 - Backend:**
   ```powershell
   cd C:\projects
   python backend/app.py
   ```

2. **Terminal 2 - Streamlit:**
   ```powershell
   cd C:\projects
   streamlit run dashboard/dashboard.py
   ```

3. **Open Frontend:**
   - Open `frontend/index.html` in your browser

---

## 📁 Project Structure

```
C:\projects\
├── backend/
│   ├── app.py              # Flask backend server
│   └── config.py           # Configuration settings
│
├── frontend/
│   ├── index.html          # Main billing page
│   ├── admin.html          # Admin dashboard
│   ├── css/
│   │   └── style.css       # Custom styling (green + white theme)
│   └── js/
│       ├── main.js         # Billing system JavaScript
│       └── admin.js        # Admin dashboard JavaScript
│
├── dashboard/
│   └── dashboard.py        # Streamlit multi-page app
│
├── data/
│   ├── generate_data.py    # Script to generate dummy data
│   ├── products.csv        # Product catalog (542 products)
│   ├── transactions.csv    # Transaction history (104,000+)
│   ├── sales.csv           # Sales data (72,000+ records)
│   ├── customers.csv       # Customer data (5,000 customers)
│   └── inventory.csv       # Inventory data (542 items)
│
├── ml_models/
│   └── models.py           # ML model implementations
│
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

---

## 📖 Usage Instructions

### Using the Billing System (Frontend)

1. **Search Products:**
   - Type product name in the search box
   - Or filter by category
   - Click "Search" or press Enter

2. **Add to Cart:**
   - Click "Add" button next to any product
   - Or manually enter Product ID and quantity

3. **Manage Cart:**
   - Use +/- buttons to adjust quantities
   - Click trash icon to remove items
   - View subtotal, GST (18%), and total

4. **Generate Invoice:**
   - Click "Generate Invoice" button
   - Review invoice in the modal
   - Click "Print" to print the invoice
   - Transaction is automatically saved to backend

### Using the Streamlit Dashboard

1. **Dashboard Page:**
   - View key metrics (Revenue, Transactions, Products, Customers)
   - See revenue trends, top categories, payment methods
   - View recent transactions

2. **Billing Page:**
   - Search and add products to cart
   - Generate invoices
   - Similar to frontend billing system

3. **Sales Forecasting:**
   - Select forecast days (7-90)
   - Optionally filter by product
   - Click "Generate Forecast"
   - View forecasted sales with charts

4. **Market Basket Analysis:**
   - Adjust minimum support and confidence
   - Click "Analyze Product Associations"
   - View frequent itemsets and association rules

5. **Customer Segmentation:**
   - Select number of segments (3-8)
   - Click "Segment Customers"
   - View segment distribution and characteristics

6. **Inventory Demand:**
   - Select a product
   - Choose forecast days
   - Click "Predict Demand"
   - View demand forecast with charts

7. **Fraud Analytics:**
   - Adjust contamination rate
   - Click "Detect Fraudulent Transactions"
   - View flagged transactions and fraud scores

8. **Reports:**
   - Select report type
   - Choose date range
   - Click "Generate Report"
   - View detailed reports with charts

---

## 🔧 Troubleshooting

### Problem: Streamlit command not found

**Solution:**
```powershell
pip install streamlit
```

Or reinstall all dependencies:
```powershell
pip install -r requirements.txt
```

### Problem: Port 8501 already in use

**Solution:**
Run Streamlit on a different port:
```powershell
streamlit run dashboard/dashboard.py --server.port 8502
```

Then open: `http://localhost:8502`

### Problem: Port 5000 already in use (Backend)

**Solution:**
Edit `backend/config.py` and change:
```python
PORT = 5001  # Change to any available port
```

### Problem: Cannot load data files

**Solution:**
1. Make sure you ran the data generation script:
   ```powershell
   python data/generate_data.py
   ```

2. Check that CSV files exist in `data/` folder:
   - `data/products.csv`
   - `data/transactions.csv`
   - `data/sales.csv`
   - `data/customers.csv`
   - `data/inventory.csv`

### Problem: Frontend cannot connect to backend

**Solution:**
1. Make sure backend is running:
   ```powershell
   python backend/app.py
   ```

2. Check that backend is accessible:
   - Open browser: `http://127.0.0.1:5000`
   - Should show API status message

3. If using CORS errors, check `backend/app.py` has:
   ```python
   from flask_cors import CORS
   CORS(app)
   ```

### Problem: Import errors in Python

**Solution:**
Reinstall dependencies:
```powershell
pip install --upgrade -r requirements.txt
```

### Problem: Prophet installation fails

**Solution:**
Prophet requires additional dependencies. Try:
```powershell
pip install prophet
```

Or on Windows, you may need:
```powershell
pip install pystan prophet
```

### Problem: Unicode errors in data generation

**Solution:**
The script has been fixed, but if you still see errors:
- Make sure you're using Python 3.8+
- Run: `python data/generate_data.py` (not from data folder)

---

## 📝 Important Notes

1. **Data Location:**
   - All CSV files must be in the `data/` folder
   - Path: `C:\projects\data\`

2. **Backend API:**
   - Default URL: `http://127.0.0.1:5000`
   - API endpoints: `/api/products`, `/api/transactions`, etc.

3. **Streamlit Dashboard:**
   - Default URL: `http://localhost:8501`
   - Auto-reloads when code changes

4. **Frontend:**
   - Works best with Live Server or local web server
   - Can work with direct file open, but some features may be limited

5. **MySQL Database:**
   - Optional - system works with CSV files by default
   - To use MySQL, edit `backend/config.py` and set `use_mysql = True`

---

## 🎯 Quick Start Commands

**Generate Data:**
```powershell
python data/generate_data.py
```

**Start Backend:**
```powershell
python backend/app.py
```

**Start Streamlit Dashboard:**
```powershell
streamlit run dashboard/dashboard.py
```

**Install Dependencies:**
```powershell
pip install -r requirements.txt
```

---

## 📞 Support

If you encounter any issues:

1. Check the **Troubleshooting** section above
2. Verify all files are in the correct folders
3. Make sure Python 3.8+ is installed
4. Ensure all dependencies are installed

---

## 🎉 Success Indicators

You'll know everything is working when:

✅ Data generation completes without errors  
✅ Backend shows "Running on http://127.0.0.1:5000"  
✅ Streamlit opens at http://localhost:8501  
✅ Frontend loads products and shows cart  
✅ All dashboard pages load without errors  

---

**Made with ❤️ for Smart Supermarket Management**

**Version 1.0** | **Last Updated: 2024**
