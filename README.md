# FarmConnect - Smart Agritech Marketplace

A comprehensive web application prototype connecting farmers and buyers through AI-powered tools.

## 🌟 Features

### 1. **AI Quality Scanner** (`/scan`)
- Upload photos of produce for instant AI grading
- Get quality scores, price predictions, and freshness assessments
- Receive actionable recommendations for optimal selling

### 2. **Live Marketplace** (`/market`)
- Forward auction system for pre-harvest crop bidding
- Real-time bidding with automatic updates
- Quality-verified listings with farmer profiles
- Time-based countdown for each auction

### 3. **Crop Doctor AI** (`/doctor`)
- Interactive chat interface for crop health queries
- AI-powered diagnosis of plant diseases and deficiencies
- Product recommendations integrated into chat responses
- Quick query buttons for common issues

### 4. **Farmer Dashboard** (`/dashboard`)
- **BNPL (Buy Now Pay Later)**: Visual credit card showing available credit
- **Live Logistics**: Real-time shipment tracking with timeline visualization
- **Sales History**: Complete transaction records
- **Market Insights**: Weather alerts, price trends, and government schemes

## 🎨 Design Philosophy

- **Mobile-First**: Fully responsive from 320px to 1920px+
- **High Contrast**: Optimized for outdoor visibility
- **Touch-Friendly**: Large buttons and input fields
- **Color Palette**:
  - Agri-Green (#2E7D32) - Primary actions
  - Earth Brown (#795548) - Secondary elements
  - Cream (#FAFAFA) - Backgrounds
  - Accent Orange (#FF6F00) - Highlights

## 🛠️ Tech Stack

- **Backend**: Python 3.8+ with Flask
- **Frontend**: HTML5, CSS3 (Flexbox/Grid), Vanilla JavaScript
- **Database**: SQLite (included)
- **Styling**: Custom CSS with mobile-first approach
- **Fonts**: Merriweather (display) + Work Sans (body)

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Install Dependencies
```bash
pip install flask
```

### Step 2: Run the Application
```bash
python app.py
```

The application will start on `http://localhost:5000`

### Step 3: Access the Application
Open your web browser and navigate to:
- **Landing Page**: http://localhost:5000/
- **Scanner**: http://localhost:5000/scan
- **Marketplace**: http://localhost:5000/market
- **Crop Doctor**: http://localhost:5000/doctor
- **Dashboard**: http://localhost:5000/dashboard

## 📁 Project Structure

```
farmconnect/
├── app.py                 # Flask application with all routes
├── farmconnect.db         # SQLite database (auto-generated)
├── templates/             # HTML templates
│   ├── index.html        # Landing page with role selection
│   ├── scan.html         # AI quality scanner interface
│   ├── market.html       # Marketplace with forward auctions
│   ├── doctor.html       # Crop doctor chat interface
│   └── dashboard.html    # Farmer dashboard
└── static/
    └── style.css         # Complete styling (5000+ lines)
```

## 🎯 Key Features Explained

### AI Quality Scanner
The scanner simulates AI-powered produce grading:
1. Users upload/drop an image
2. Loading spinner appears (2.5 seconds)
3. Results displayed in organized cards:
   - Quality grade (A/B/C)
   - Confidence score
   - Price predictions
   - Weight estimates
   - Freshness metrics
   - Recommendations

**Implementation**: Uses mock backend response. In production, integrate computer vision API.

### Forward Auctions
Buyers can bid on crops before harvest:
- Current bid displayed prominently
- Time-remaining countdown
- Progress bar visualization
- Modal form for bid placement
- Real-time updates (30-second refresh)
- Validation: New bids must exceed current bid

**Database**: Uses SQLite with `products` and `bids` tables.

### Crop Doctor AI
Chat interface with contextual responses:
- User types symptoms
- AI analyzes keywords
- Returns diagnosis card with:
  - Severity badge
  - Treatment solutions
  - Product recommendations
- Product links embedded in chat

**Logic**: Keyword-based matching in backend. Can be upgraded to ML model.

### Farmer Dashboard
Comprehensive view of farmer operations:
1. **BNPL Credit Card**:
   - Visual credit representation
   - Animated progress bar
   - Next payment reminder
   
2. **Live Logistics**:
   - Timeline with status markers
   - Completed/Active/Pending states
   - Pulsing animation for active shipments
   
3. **Sales & Insights**:
   - Transaction history table
   - Market price alerts
   - Weather warnings
   - Government schemes

## 🎨 Responsive Breakpoints

```css
/* Mobile First (default) */
320px - 767px: Single column layout

/* Tablet */
768px - 1023px: 2-column grid for most sections

/* Desktop */
1024px+: 3-column grid, expanded navigation
```

## 🔧 Customization

### Colors
Edit CSS variables in `static/style.css`:
```css
:root {
  --agri-green: #2E7D32;
  --earth-brown: #795548;
  --cream: #FAFAFA;
  /* ... */
}
```

### Database
Add more products in `app.py`:
```python
sample_products = [
    ('Product Name', 'Farmer', 'Date', current_bid, base_price, 'icon', hours)
]
```

### Mock Responses
Update AI responses in `app.py`:
- Scanner: `analyze_scan()` function
- Crop Doctor: `ask_doctor()` function responses dictionary

## 📱 Mobile Optimization

- Touch targets minimum 44x44px
- High-contrast text (4.5:1 ratio)
- Large input fields
- Swipe-friendly cards
- Reduced animations for low-end devices

## 🚀 Production Deployment

For production use:

1. **Replace Mock Data**:
   - Integrate real ML model for scanner
   - Connect to production database
   - Add authentication system

2. **Security**:
   - Enable HTTPS
   - Implement CSRF protection
   - Add rate limiting
   - Secure API endpoints

3. **Performance**:
   - Minify CSS/JS
   - Enable caching
   - Use CDN for static assets
   - Optimize images

4. **Monitoring**:
   - Add logging
   - Set up error tracking
   - Monitor uptime
   - Track user analytics

## 🐛 Troubleshooting

### Database Issues
```bash
# Delete and regenerate database
rm farmconnect.db
python app.py  # Will auto-create new DB
```

### Port Already in Use
```python
# Change port in app.py
app.run(debug=True, host='0.0.0.0', port=5001)
```

### CSS Not Loading
Check Flask static file serving:
```python
# Verify in app.py
app = Flask(__name__)  # Should automatically find /static
```

## 📄 License

This is a prototype project for demonstration purposes.

## 🤝 Support

For issues or questions:
1. Check the troubleshooting section
2. Review the code comments in `app.py`
3. Inspect browser console for JavaScript errors
4. Verify Flask is running without errors

## 🎉 Demo Credentials

The app works without authentication. Sample data includes:
- **Farmer**: Rajesh Kumar
- **Products**: 6 sample listings
- **Credit Limit**: ₹100,000 with ₹20,000 used

---

**Built with ❤️ for farmers and agricultural innovation**
