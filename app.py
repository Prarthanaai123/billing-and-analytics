"""
Flask Backend API for Smart Supermarket System
Run with: python backend/app.py
"""

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import pandas as pd
import os
from datetime import datetime
import json

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend

# Import config
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from config import *

# Load data on startup
def load_data():
    """Load CSV data into memory"""
    global products_df, transactions_df, sales_df, customers_df, inventory_df
    
    try:
        products_df = pd.read_csv(PRODUCTS_FILE)
        transactions_df = pd.read_csv(TRANSACTIONS_FILE)
        sales_df = pd.read_csv(SALES_FILE)
        customers_df = pd.read_csv(CUSTOMERS_FILE)
        inventory_df = pd.read_csv(INVENTORY_FILE)
        print("✓ Data loaded successfully")
    except Exception as e:
        print(f"Error loading data: {e}")
        products_df = pd.DataFrame()
        transactions_df = pd.DataFrame()
        sales_df = pd.DataFrame()
        customers_df = pd.DataFrame()
        inventory_df = pd.DataFrame()

load_data()

# ==================== API ROUTES ====================

@app.route('/')
def index():
    """API health check"""
    return jsonify({
        'status': 'success',
        'message': 'Smart Supermarket API is running',
        'endpoints': {
            'products': '/api/products',
            'transactions': '/api/transactions',
            'sales': '/api/sales',
            'customers': '/api/customers',
            'inventory': '/api/inventory'
        }
    })

@app.route('/api/products', methods=['GET'])
def get_products():
    """Get all products or search products"""
    try:
        query = request.args.get('q', '').lower()
        category = request.args.get('category', '')
        
        df = products_df.copy()
        
        if query:
            df = df[df['product_name'].str.lower().str.contains(query, na=False)]
        
        if category:
            df = df[df['category'] == category]
        
        return jsonify({
            'status': 'success',
            'count': len(df),
            'data': df.to_dict('records')
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """Get single product by ID"""
    try:
        product = products_df[products_df['product_id'] == product_id]
        if len(product) == 0:
            return jsonify({'status': 'error', 'message': 'Product not found'}), 404
        
        return jsonify({
            'status': 'success',
            'data': product.iloc[0].to_dict()
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Get all product categories"""
    try:
        categories = products_df['category'].unique().tolist()
        return jsonify({
            'status': 'success',
            'data': categories
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/transactions', methods=['GET', 'POST'])
def handle_transactions():
    """Get all transactions or create new transaction"""
    try:
        if request.method == 'GET':
            limit = request.args.get('limit', 100, type=int)
            df = transactions_df.head(limit)
            return jsonify({
                'status': 'success',
                'count': len(df),
                'data': df.to_dict('records')
            })
        
        elif request.method == 'POST':
            # Create new transaction
            data = request.json
            new_transaction = {
                'transaction_id': len(transactions_df) + 1,
                'date': datetime.now().strftime('%Y-%m-%d'),
                'time': datetime.now().strftime('%H:%M:%S'),
                'customer_id': data.get('customer_id', 0),
                'num_items': data.get('num_items', 0),
                'subtotal': data.get('subtotal', 0),
                'gst_rate': 18,
                'gst_amount': data.get('gst_amount', 0),
                'total_amount': data.get('total_amount', 0),
                'payment_method': data.get('payment_method', 'Cash'),
                'cashier_id': data.get('cashier_id', 1),
                'store_location': data.get('store_location', 'Store A'),
                'status': 'Completed'
            }
            
            # Append to dataframe (in production, save to database)
            global transactions_df
            transactions_df = pd.concat([transactions_df, pd.DataFrame([new_transaction])], ignore_index=True)
            
            return jsonify({
                'status': 'success',
                'message': 'Transaction created',
                'data': new_transaction
            }), 201
    
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/sales', methods=['GET'])
def get_sales():
    """Get sales data with optional filters"""
    try:
        start_date = request.args.get('start_date', '')
        end_date = request.args.get('end_date', '')
        category = request.args.get('category', '')
        
        df = sales_df.copy()
        
        if start_date:
            df = df[df['date'] >= start_date]
        if end_date:
            df = df[df['date'] <= end_date]
        if category:
            df = df[df['category'] == category]
        
        return jsonify({
            'status': 'success',
            'count': len(df),
            'data': df.to_dict('records')
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/customers', methods=['GET'])
def get_customers():
    """Get all customers"""
    try:
        query = request.args.get('q', '').lower()
        df = customers_df.copy()
        
        if query:
            df = df[
                df['first_name'].str.lower().str.contains(query, na=False) |
                df['last_name'].str.lower().str.contains(query, na=False) |
                df['email'].str.lower().str.contains(query, na=False)
            ]
        
        return jsonify({
            'status': 'success',
            'count': len(df),
            'data': df.to_dict('records')
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/inventory', methods=['GET'])
def get_inventory():
    """Get inventory data"""
    try:
        status = request.args.get('status', '')
        df = inventory_df.copy()
        
        if status:
            df = df[df['status'] == status]
        
        return jsonify({
            'status': 'success',
            'count': len(df),
            'data': df.to_dict('records')
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get dashboard statistics"""
    try:
        stats = {
            'total_products': len(products_df),
            'total_customers': len(customers_df),
            'total_transactions': len(transactions_df),
            'total_revenue': float(transactions_df['total_amount'].sum()),
            'low_stock_items': len(inventory_df[inventory_df['status'] == 'Low Stock']),
            'out_of_stock_items': len(inventory_df[inventory_df['status'] == 'Out of Stock']),
            'avg_transaction_value': float(transactions_df['total_amount'].mean()),
            'total_sales_today': len(transactions_df[transactions_df['date'] == datetime.now().strftime('%Y-%m-%d')])
        }
        
        return jsonify({
            'status': 'success',
            'data': stats
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

if __name__ == '__main__':
    print("=" * 50)
    print("🛒 Smart Supermarket Backend API")
    print("=" * 50)
    print(f"Running on http://127.0.0.1:{PORT}")
    print("Press CTRL+C to stop")
    print("=" * 50)
    app.run(debug=DEBUG, port=PORT, host='0.0.0.0')

