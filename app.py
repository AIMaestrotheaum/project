from flask import Flask, render_template, request, jsonify, redirect, url_for
import sqlite3
from datetime import datetime, timedelta
import os

app = Flask(__name__)
app.secret_key = 'farmconnect_secret_key_2026'

# Database initialization
def init_db():
    conn = sqlite3.connect('farmconnect.db')
    c = conn.cursor()
    
    # Create products table
    c.execute('''CREATE TABLE IF NOT EXISTS products
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT,
                  farmer TEXT,
                  harvest_date TEXT,
                  current_bid REAL,
                  base_price REAL,
                  image TEXT,
                  time_remaining INTEGER)''')
    
    # Create bids table
    c.execute('''CREATE TABLE IF NOT EXISTS bids
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  product_id INTEGER,
                  buyer TEXT,
                  amount REAL,
                  timestamp TEXT)''')
    
    # Insert sample products if empty
    c.execute("SELECT COUNT(*) FROM products")
    if c.fetchone()[0] == 0:
        sample_products = [
            ('Organic Tomatoes', 'Rajesh Kumar', '2026-02-15', 450.00, 400.00, 'tomatoes.jpg', 48),
            ('Fresh Wheat', 'Priya Sharma', '2026-02-20', 280.00, 250.00, 'wheat.jpg', 72),
            ('Premium Mangoes', 'Amit Patel', '2026-03-10', 650.00, 600.00, 'mangoes.jpg', 120),
            ('Basmati Rice', 'Suresh Reddy', '2026-02-25', 520.00, 480.00, 'rice.jpg', 96),
            ('Green Chilies', 'Lakshmi Devi', '2026-02-12', 180.00, 150.00, 'chilies.jpg', 36),
            ('Sweet Corn', 'Vikram Singh', '2026-02-18', 320.00, 300.00, 'corn.jpg', 60)
        ]
        c.executemany('INSERT INTO products (name, farmer, harvest_date, current_bid, base_price, image, time_remaining) VALUES (?, ?, ?, ?, ?, ?, ?)', 
                      sample_products)
    
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

# Routes
@app.route('/')
def index():
    """Landing page with role selection"""
    return render_template('index.html')

@app.route('/scan')
def scan():
    """AI Quality Scanner interface"""
    return render_template('scan.html')

@app.route('/scan/analyze', methods=['POST'])
def analyze_scan():
    """Mock analysis endpoint for scanner"""
    # In a real app, this would process the image with ML
    mock_results = {
        'quality': 'Grade A',
        'confidence': 94,
        'predicted_price': '₹1,200',
        'predicted_price_per_kg': '₹45',
        'weight_estimate': '26.7 kg',
        'defects': 'None detected',
        'freshness': 'Excellent (98%)',
        'color': 'Vibrant Red',
        'size': 'Medium-Large',
        'recommendations': [
            'Optimal for premium markets',
            'Best if sold within 3-4 days',
            'Consider cold storage for longer shelf life'
        ]
    }
    return jsonify(mock_results)

@app.route('/market')
def market():
    """Live marketplace with forward auctions"""
    conn = sqlite3.connect('farmconnect.db')
    c = conn.cursor()
    c.execute('SELECT * FROM products ORDER BY time_remaining ASC')
    products = c.fetchall()
    conn.close()
    
    return render_template('market.html', products=products)

@app.route('/market/bid', methods=['POST'])
def place_bid():
    """Handle bid placement"""
    data = request.form
    product_id = data.get('product_id')
    bid_amount = float(data.get('bid_amount'))
    buyer_name = data.get('buyer_name', 'Anonymous Buyer')
    
    conn = sqlite3.connect('farmconnect.db')
    c = conn.cursor()
    
    # Get current bid
    c.execute('SELECT current_bid FROM products WHERE id = ?', (product_id,))
    current_bid = c.fetchone()[0]
    
    # Update if new bid is higher
    if bid_amount > current_bid:
        c.execute('UPDATE products SET current_bid = ? WHERE id = ?', (bid_amount, product_id))
        c.execute('INSERT INTO bids (product_id, buyer, amount, timestamp) VALUES (?, ?, ?, ?)',
                  (product_id, buyer_name, bid_amount, datetime.now().isoformat()))
        conn.commit()
        success = True
    else:
        success = False
    
    conn.close()
    
    return jsonify({'success': success, 'new_bid': bid_amount if success else current_bid})

@app.route('/doctor')
def doctor():
    """Crop Doctor AI chat interface"""
    return render_template('doctor.html')

@app.route('/doctor/ask', methods=['POST'])
def ask_doctor():
    """Handle crop doctor queries"""
    data = request.json
    question = data.get('question', '').lower()
    
    # Mock AI responses based on keywords
    responses = {
        'yellow': {
            'response': 'Yellow leaves typically indicate nitrogen deficiency or overwatering. Based on your description, I recommend:',
            'diagnosis': 'Nitrogen Deficiency',
            'severity': 'Moderate',
            'solutions': [
                'Apply nitrogen-rich fertilizer (NPK 20-10-10)',
                'Reduce watering frequency to prevent root rot',
                'Check soil pH - should be between 6.0-7.0'
            ],
            'product': {
                'name': 'NPK Advanced Fertilizer (20-10-10)',
                'price': '₹450 per 5kg bag',
                'link': '#'
            }
        },
        'pest': {
            'response': 'Pest damage can severely impact your yield. Let me help you identify and treat the issue:',
            'diagnosis': 'Pest Infestation',
            'severity': 'High',
            'solutions': [
                'Apply neem-based organic pesticide immediately',
                'Remove heavily infested leaves',
                'Introduce beneficial insects like ladybugs'
            ],
            'product': {
                'name': 'Organic Neem Pesticide Spray',
                'price': '₹280 per liter',
                'link': '#'
            }
        },
        'spot': {
            'response': 'Spots on leaves often indicate fungal infection. Here\'s what you should do:',
            'diagnosis': 'Fungal Leaf Spot',
            'severity': 'Moderate',
            'solutions': [
                'Apply copper-based fungicide',
                'Improve air circulation around plants',
                'Water at the base, not on leaves'
            ],
            'product': {
                'name': 'Copper Fungicide Solution',
                'price': '₹350 per 500ml',
                'link': '#'
            }
        },
        'default': {
            'response': 'I can help diagnose crop issues! Please describe the problem in detail:',
            'diagnosis': 'General Query',
            'severity': 'N/A',
            'solutions': [
                'Provide more details about leaf color/texture',
                'Mention any visible pests or damage',
                'Share recent weather or watering patterns'
            ],
            'product': None
        }
    }
    
    # Determine response based on keywords
    for key in responses:
        if key in question:
            return jsonify(responses[key])
    
    return jsonify(responses['default'])

@app.route('/dashboard')
def dashboard():
    """Farmer dashboard with logistics and BNPL"""
    # Mock data for dashboard
    dashboard_data = {
        'farmer_name': 'Rajesh Kumar',
        'bnpl': {
            'credit_used': 20000,
            'credit_limit': 100000,
            'percentage': 20,
            'next_payment': '₹5,000 due on Feb 10, 2026'
        },
        'logistics': [
            {
                'status': 'completed',
                'title': 'Order Picked Up',
                'time': '2 hours ago',
                'description': 'Truck loaded with 500kg tomatoes'
            },
            {
                'status': 'active',
                'title': 'In Transit',
                'time': 'Arriving in 2 hours',
                'description': 'Location: Highway NH-48, near Surat'
            },
            {
                'status': 'pending',
                'title': 'Quality Check',
                'time': 'Estimated 4 hours',
                'description': 'At buyer warehouse'
            },
            {
                'status': 'pending',
                'title': 'Payment Release',
                'time': 'Estimated 6 hours',
                'description': 'After quality verification'
            }
        ],
        'recent_sales': [
            {'product': 'Organic Tomatoes', 'amount': '₹22,500', 'date': 'Jan 27, 2026'},
            {'product': 'Green Chilies', 'amount': '₹8,900', 'date': 'Jan 25, 2026'},
            {'product': 'Sweet Corn', 'amount': '₹15,300', 'date': 'Jan 23, 2026'}
        ]
    }
    
    return render_template('dashboard.html', data=dashboard_data)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
