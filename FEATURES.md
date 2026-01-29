# FarmConnect Feature Documentation

## Complete Feature Breakdown

### 1. Landing Page (`/`)

**Purpose**: Role-based entry point for farmers and buyers

**Components**:
- Hero section with gradient background and grid pattern overlay
- Two role selection cards:
  - Farmer card: Links to Scanner, Crop Doctor, Dashboard
  - Buyer card: Links to Market, Scanner
- Feature showcase grid (6 features)
- Call-to-action footer

**Visual Elements**:
- Animated hover effects on role cards (scale + border)
- Icon-based feature cards
- Responsive 1→2 column layout

**User Flow**:
1. User arrives at landing page
2. Identifies as Farmer or Buyer
3. Selects appropriate action
4. Navigates to feature page

---

### 2. AI Quality Scanner (`/scan`)

**Purpose**: Computer vision-based produce quality grading

**Interface Components**:
1. **Upload Zone**:
   - Drag-and-drop area
   - Click-to-upload button
   - File type validation (JPG, PNG)
   
2. **Loading State**:
   - Animated spinner
   - Processing message
   - 2.5-second delay simulation

3. **Results Display**:
   - Quality badge (Grade A/B/C)
   - Confidence percentage
   - 6-metric grid:
     * Predicted total price
     * Per-kg rate
     * Weight estimate
     * Freshness score
     * Defect count
     * Color quality
   - Recommendations list
   - Action buttons (List, Scan Another, Print)

**Technical Implementation**:
```javascript
// Drag-and-drop handling
uploadZone.addEventListener('drop', handleFile)

// Mock API call
fetch('/scan/analyze', {method: 'POST'})
  .then(response => response.json())
  .then(data => displayResults(data))
```

**Backend Logic** (`app.py`):
```python
@app.route('/scan/analyze', methods=['POST'])
def analyze_scan():
    return jsonify({
        'quality': 'Grade A',
        'confidence': 94,
        'predicted_price': '₹1,200',
        # ... more fields
    })
```

**Use Cases**:
- Farmer wants to know crop value before listing
- Buyer wants to verify quality claims
- Market inspector needs quality report

---

### 3. Live Marketplace (`/market`)

**Purpose**: Forward auction system for pre-harvest trading

**Interface Components**:

1. **Stats Dashboard**:
   - Active listings count
   - Total farmers
   - Today's trading volume

2. **Product Cards** (Grid Layout):
   - Crop icon (emoji)
   - Product name and farmer
   - Harvest date
   - Base price vs current bid
   - Time remaining (hours)
   - Progress bar visualization
   - "Place Bid" button

3. **Bid Modal**:
   - Product context
   - Current bid display
   - Input fields:
     * Buyer name
     * Bid amount (validated)
     * Contact number
   - Submit button

**Bidding Logic**:
```javascript
function submitBid(event) {
    // Validate bid > current bid
    if (bidAmount <= currentBid) {
        alert('Bid must be higher');
        return;
    }
    
    // Submit to backend
    fetch('/market/bid', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            updateBidDisplay(data.new_bid);
        }
    });
}
```

**Database Schema**:
```sql
-- Products table
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT,
    farmer TEXT,
    harvest_date TEXT,
    current_bid REAL,
    base_price REAL,
    image TEXT,
    time_remaining INTEGER
);

-- Bids table
CREATE TABLE bids (
    id INTEGER PRIMARY KEY,
    product_id INTEGER,
    buyer TEXT,
    amount REAL,
    timestamp TEXT
);
```

**Features**:
- Auto-refresh every 30 seconds
- Real-time bid updates
- Modal-based bidding
- Input validation
- Responsive grid (1→2→3 columns)

---

### 4. Crop Doctor AI (`/doctor`)

**Purpose**: AI-powered crop health diagnosis and treatment advice

**Interface Components**:

1. **Chat Window**:
   - Fixed height (80vh)
   - Scrollable message area
   - User/AI message bubbles
   - Typing indicator

2. **Message Types**:
   - **User Messages**: Green background, right-aligned
   - **AI Messages**: White background, left-aligned
   - **Diagnosis Cards**: Structured response with:
     * Diagnosis name
     * Severity badge (High/Moderate/Low)
     * Solutions list
     * Product recommendations

3. **Input Area**:
   - Text input field
   - Send button
   - Quick query buttons (for common issues)

**AI Response Logic**:
```python
responses = {
    'yellow': {
        'response': 'Yellow leaves indicate...',
        'diagnosis': 'Nitrogen Deficiency',
        'severity': 'Moderate',
        'solutions': [...],
        'product': {
            'name': 'NPK Fertilizer',
            'price': '₹450',
            'link': '#'
        }
    },
    # ... more patterns
}
```

**Keyword Matching**:
- "yellow" → Nitrogen deficiency
- "pest" → Pest infestation
- "spot" → Fungal disease
- Default → General guidance

**Product Integration**:
```html
<div class="product-recommendation">
    <h4>💊 Recommended Product</h4>
    <p><strong>NPK Fertilizer</strong></p>
    <p>Price: ₹450</p>
    <button onclick="buyProduct()">Buy Now</button>
</div>
```

**Quick Query Buttons**:
- "My leaves are turning yellow"
- "I see pests on my plants"
- "My plant has brown spots"

---

### 5. Farmer Dashboard (`/dashboard`)

**Purpose**: Comprehensive farmer operations hub

**Sections**:

#### A. Top Stats Bar
```html
<div class="stats-grid">
    <div>This Month's Sales: ₹48.2K</div>
    <div>Active Listings: 12</div>
    <div>Quality Rating: 98%</div>
    <div>Total Orders: 245</div>
</div>
```

#### B. BNPL Credit Card
**Visual Design**:
- Credit card mockup with chip
- Gradient background (brown tones)
- Glass morphism effect
- Animated fill bar

**Data Display**:
```javascript
{
    credit_used: 20000,
    credit_limit: 100000,
    percentage: 20,
    next_payment: '₹5,000 due on Feb 10'
}
```

**Features**:
- Visual credit representation
- Percentage bar with animation
- Next payment reminder
- Action buttons (Request Credit, Make Payment)
- Usage tips panel

**CSS Animation**:
```javascript
window.addEventListener('load', () => {
    creditBar.style.width = '0%';
    setTimeout(() => {
        creditBar.style.width = targetWidth;
    }, 500);
});
```

#### C. Live Logistics Tracking
**Timeline Component**:
```html
<div class="timeline">
    <div class="timeline-item completed">
        <div class="timeline-marker"></div>
        <div class="timeline-content">
            <div class="timeline-title">Order Picked Up</div>
            <div class="timeline-time">2 hours ago</div>
            <div class="timeline-description">Details...</div>
        </div>
    </div>
    <!-- More items -->
</div>
```

**Status Types**:
1. **Completed**: Green marker, filled
2. **Active**: Green marker with pulsing animation
3. **Pending**: Gray marker, empty

**Pulsing Animation** (for active shipment):
```css
@keyframes pulse {
    0%, 100% { box-shadow: 0 0 0 4px rgba(46, 125, 50, 0.2); }
    50% { box-shadow: 0 0 0 8px rgba(46, 125, 50, 0.1); }
}
```

**Features**:
- 4-stage tracking
- Real-time status
- GPS tracking button
- Call driver button
- Auto-refresh every 2 minutes

#### D. Recent Sales Table
```html
<table class="sales-table">
    <thead>
        <tr>
            <th>Product</th>
            <th>Amount</th>
            <th>Date</th>
            <th>Status</th>
        </tr>
    </thead>
    <tbody>
        <!-- Sales rows -->
    </tbody>
</table>
```

#### E. Quick Actions
3-column grid with:
- Scan Quality → Links to `/scan`
- New Listing → Links to `/market`
- Crop Doctor → Links to `/doctor`

#### F. Market Insights
**Three Insight Cards**:
1. **Price Trends**:
   - Green background
   - "Tomato Prices Up 15%"
   - Current market rates

2. **Weather Alerts**:
   - Orange background
   - "Rain Expected"
   - Farming recommendations

3. **Government Schemes**:
   - Blue background
   - "New Subsidy Available"
   - Application details

---

## Design System

### Color Palette
```css
--agri-green: #2E7D32      /* Primary actions */
--agri-green-dark: #1B5E20 /* Hover states */
--agri-green-light: #4CAF50 /* Accents */
--earth-brown: #795548      /* Secondary */
--cream: #FAFAFA            /* Backgrounds */
--accent-orange: #FF6F00    /* Highlights */
--accent-gold: #FFA000      /* Special elements */
```

### Typography
```css
--font-display: 'Merriweather', serif  /* Headings */
--font-body: 'Work Sans', sans-serif   /* Body text */
```

**Font Sizes**:
- h1: 2.5rem (mobile) → 3.5rem (desktop)
- h2: 2rem
- h3: 1.5rem
- Body: 1rem (16px)

### Spacing Scale
```css
--spacing-xs: 0.5rem   /* 8px */
--spacing-sm: 1rem     /* 16px */
--spacing-md: 1.5rem   /* 24px */
--spacing-lg: 2rem     /* 32px */
--spacing-xl: 3rem     /* 48px */
--spacing-xxl: 4rem    /* 64px */
```

### Border Radius
```css
--radius-sm: 8px
--radius-md: 12px
--radius-lg: 16px
--radius-xl: 24px
```

### Shadows
```css
--shadow: rgba(0, 0, 0, 0.15)
--shadow-heavy: rgba(0, 0, 0, 0.3)

/* Usage */
box-shadow: 0 4px 12px var(--shadow);
box-shadow: 0 8px 24px var(--shadow-heavy);
```

### Transitions
```css
--transition-fast: 0.2s ease
--transition-normal: 0.3s ease
--transition-slow: 0.5s ease
```

---

## Responsive Behavior

### Mobile (320px - 767px)
- Single column layout
- Stacked navigation
- Full-width cards
- Large touch targets (44px minimum)
- Simplified stats display

### Tablet (768px - 1023px)
- 2-column grid for most sections
- Visible navigation bar
- Product cards: 2 per row
- Expanded dashboard sections

### Desktop (1024px+)
- 3-column grid
- Full navigation with all links
- Product cards: 3 per row
- Side-by-side dashboard layout
- Hover effects enabled

---

## Accessibility Features

1. **Keyboard Navigation**:
   - All interactive elements focusable
   - Focus indicators (3px green outline)
   - Tab order follows visual flow

2. **Screen Readers**:
   - Semantic HTML (`<nav>`, `<main>`, `<article>`)
   - Alt text on all images
   - ARIA labels where needed

3. **Visual**:
   - High contrast text (4.5:1 minimum)
   - Large fonts (minimum 16px)
   - Clear focus states
   - No color-only indicators

4. **Mobile**:
   - Touch targets 44x44px minimum
   - Pinch-to-zoom enabled
   - No horizontal scrolling

---

## Performance Optimizations

1. **CSS**:
   - Single stylesheet (reduces HTTP requests)
   - CSS-only animations (no JS overhead)
   - Mobile-first approach (faster initial load)

2. **JavaScript**:
   - Vanilla JS (no framework overhead)
   - Event delegation where possible
   - Debounced scroll/resize handlers

3. **Images**:
   - Emoji icons (no image files needed)
   - SVG for logos and graphics
   - Lazy loading for future enhancements

4. **Database**:
   - SQLite (no server overhead)
   - Indexed queries
   - Connection pooling ready

---

## Future Enhancement Ideas

1. **Authentication**:
   - User registration/login
   - Session management
   - Role-based access control

2. **Real AI Integration**:
   - TensorFlow.js for scanner
   - NLP model for crop doctor
   - Price prediction ML model

3. **Advanced Features**:
   - Real-time chat between farmer/buyer
   - Payment gateway integration
   - SMS/email notifications
   - PDF invoice generation

4. **Analytics**:
   - User behavior tracking
   - Sales analytics dashboard
   - Market trend charts
   - Performance metrics

5. **Mobile Apps**:
   - React Native version
   - Offline mode support
   - Push notifications
   - Camera integration

---

## Code Quality Standards

1. **Python**:
   - PEP 8 style guide
   - Docstrings for all functions
   - Type hints where appropriate
   - Error handling with try-except

2. **JavaScript**:
   - Consistent naming (camelCase)
   - Comments for complex logic
   - Error handling in fetch calls
   - Separation of concerns

3. **HTML**:
   - Semantic markup
   - Proper indentation
   - Accessible forms
   - Valid HTML5

4. **CSS**:
   - Mobile-first approach
   - CSS custom properties (variables)
   - BEM naming where appropriate
   - Organized by component

---

## Testing Checklist

### Functionality
- [ ] All routes return 200 status
- [ ] Database initializes correctly
- [ ] Forms submit without errors
- [ ] AJAX calls succeed
- [ ] Validation works properly

### UI/UX
- [ ] Responsive on all screen sizes
- [ ] Touch targets adequate size
- [ ] Hover effects work
- [ ] Animations smooth
- [ ] No horizontal scroll

### Accessibility
- [ ] Keyboard navigation works
- [ ] Focus indicators visible
- [ ] Color contrast sufficient
- [ ] Screen reader friendly
- [ ] No JS errors in console

### Browser Compatibility
- [ ] Chrome/Edge (latest)
- [ ] Firefox (latest)
- [ ] Safari (latest)
- [ ] Mobile browsers (iOS/Android)

---

This documentation provides a complete reference for understanding, maintaining, and extending the FarmConnect application.
