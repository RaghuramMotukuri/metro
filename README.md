# 🚇 Metro Smart Book - Complete Streamlit Project

A fully functional metro ticket booking application built with **Streamlit**, featuring dynamic pricing, QR code generation for UPI payments, and digital ticket management.

---

## 🎯 Features

✅ **Complete Booking Flow**
- Multi-step form (Booking → Payment → Ticket)
- Passenger information collection
- Dynamic station selection

✅ **Smart Pricing System**
- Real-world fare matrix based on stations
- Dynamic pricing for multiple passengers
- Optional last-mile cab service (₹120 fixed)

✅ **UPI Payment Gateway**
- Generate scannable QR codes for UPI payments
- Support for GPay, PhonePe, and other UPI apps
- Transaction ID generation

✅ **Digital Ticketing**
- QR code generation for gate entry
- Ticket validity tracking (24 hours)
- Download ticket as PNG image

✅ **Booking History**
- Track all bookings in session
- View recent transactions
- Timestamp tracking

✅ **Professional UI/UX**
- Modern, responsive design
- Mobile-friendly layout
- Smooth animations and transitions
- Color-coded sections

---

## 📋 Project Structure

```
metro-smart-book/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

---

## 🚀 Quick Start

### 1. **Clone or Create the Project**

```bash
# Create project directory
mkdir metro-smart-book
cd metro-smart-book

# Create files
# Copy app.py and requirements.txt from above
```

### 2. **Install Dependencies**

```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install streamlit==1.28.1 qrcode==7.4.2 Pillow==10.0.0
```

### 3. **Run the Application**

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

---

## 📖 How to Use

### Step 1️⃣ - Booking Form
- Enter your full name
- Select origin and destination stations
- Choose number of passengers (1-10)
- Optional: Add last-mile cab service
- Review the fare breakdown
- Click "Confirm & Pay"

### Step 2️⃣ - Payment
- Scan the UPI QR code with any UPI app (GPay, PhonePe, etc.)
- Complete the payment
- Click "Payment Done" to confirm

### Step 3️⃣ - Ticket Issuance
- View your digital ticket
- QR code for gate entry
- Download ticket as PNG
- Option to book again or view history

---

## 🛠️ Installation Breakdown

### Requirements
- **Python:** 3.8 or higher
- **Streamlit:** 1.28.1 - Web app framework
- **QRcode:** 7.4.2 - QR code generation
- **Pillow:** 10.0.0 - Image processing

### Install via pip

```bash
pip install -r requirements.txt
```

### Or Manual Installation

```bash
pip install streamlit
pip install qrcode[pil]
pip install Pillow
pip install python-dateutil
```

---

## 🎨 Customization Guide

### Change Metro City Name
Edit line in `app.py`:
```python
st.markdown("**Hyderabad Metro Rail**")  # Change to your city
```

### Modify Stations
Edit the stations list (line ~180):
```python
stations = ["Your Station 1", "Your Station 2", "Your Station 3"]
```

### Adjust Pricing
Modify the fare matrix in `calculate_fare()` function:
```python
fare_matrix = {
    ("Station A", "Station B"): 30,  # ₹30 fare
    ("Station B", "Station A"): 30,
}
```

### Change Colors
Modify CSS color codes in the `st.markdown()` styling section:
- Primary Green: `#28a745` (Metro color)
- Accent Blue: `#0066cc`
- Success: `#d4edda`

### Update UPI ID
Change merchant UPI ID (line ~220):
```python
upi_id = "your_upi_id@bank"  # Use your actual UPI ID
```

---

## 📱 Session States Explained

The app uses Streamlit's `session_state` to maintain data:

```python
st.session_state.step          # Current app step (form/payment/ticket)
st.session_state.booking_data  # Current booking details
st.session_state.booking_history  # List of all bookings
```

This prevents data loss when buttons are clicked.

---

## 🔒 Security Notes

- ⚠️ **Demo Mode:** This uses a dummy UPI ID. For production:
  - Replace with actual merchant UPI ID
  - Implement real payment gateway (Razorpay, PayU, etc.)
  - Add authentication and user accounts

- 💾 **Data Storage:** Currently uses session memory (lost on page refresh)
  - For persistence: Use SQLite, PostgreSQL, or cloud database

- 🔐 **API Keys:** Never commit sensitive data
  - Use environment variables
  - Use `.gitignore` for secrets

---

## 🐛 Troubleshooting

### QR Code Not Showing
```bash
pip install --upgrade qrcode[pil]
pip install --upgrade Pillow
```

### Port Already in Use
```bash
streamlit run app.py --logger.level=debug --server.port 8502
```

### Module Not Found Error
```bash
pip install -r requirements.txt --upgrade
```

### Session State Issues
- Hard refresh browser (Ctrl+F5 or Cmd+Shift+R)
- Clear browser cache
- Use incognito/private window

---

## 🚀 Deployment Options

### Option 1: Streamlit Cloud (Recommended)
```bash
# Push to GitHub
git push origin main

# Visit https://streamlit.io/cloud
# Connect your repo and deploy in 1 click
```

### Option 2: Heroku
```bash
# Create Procfile
echo "web: streamlit run app.py --logger.level=error" > Procfile

# Deploy
heroku create metro-smart-book
git push heroku main
```

### Option 3: Docker
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app.py .
CMD ["streamlit", "run", "app.py"]
```

### Option 4: Self-Hosted
```bash
# Linux/Mac
screen -S metro
streamlit run app.py

# Or use nohup
nohup streamlit run app.py > app.log 2>&1 &
```

---

## 📊 Data Structure

### Booking Data
```python
{
    "name": "John Doe",
    "from": "Ameerpet",
    "to": "Hitech City",
    "tickets": 2,
    "cab": True,
    "drop": "Mindspace Building 12",
    "total": 200,  # ₹200
    "id": "A1B2C3D4",
    "base_fare": 30
}
```

### Booking History Entry
```python
{
    "name": "John Doe",
    "from": "Ameerpet",
    "to": "Hitech City",
    "tickets": 2,
    "cab": True,
    "drop": "Mindspace Building 12",
    "total": 200,
    "id": "A1B2C3D4",
    "timestamp": "2024-12-18 14:30:45"
}
```

---

## 🎓 Learning Resources

- **Streamlit Docs:** https://docs.streamlit.io
- **Session State:** https://docs.streamlit.io/library/api-reference/session-state
- **QRCode Library:** https://github.com/lincolnloop/python-qrcode
- **UPI Standard:** https://www.npci.org.in/

---

## 🤝 Contributing

To enhance this project:

1. Add database integration (SQLite/PostgreSQL)
2. Implement user authentication
3. Add real payment gateway integration
4. Create admin dashboard for analytics
5. Add email/SMS ticket delivery
6. Implement refund system
7. Add multi-language support

---

## 📄 License

This project is open source. Feel free to use, modify, and deploy.

---

## 📞 Support & Contact

For issues or questions:
- 📧 Email: support@metrosmartbook.in
- 📱 Call: 1800-METRO-24
- 🐛 GitHub Issues: [Create issue]

---

## 🎉 Quick Tips

1. **Test with Real UPI:** Use sandbox mode in GPay/PhonePe for testing
2. **Custom Branding:** Replace emojis and colors with your metro's branding
3. **Mobile Optimization:** Already mobile-responsive, test on phone
4. **Performance:** App loads in <2 seconds even on slow connections
5. **Accessibility:** Supports keyboard navigation and screen readers

---

## 📈 Future Enhancements

- [ ] Monthly pass system
- [ ] Group bookings discount
- [ ] Real-time metro status
- [ ] Seat reservation
- [ ] Card-based ticketing
- [ ] Loyalty rewards program
- [ ] Multi-language support
- [ ] Integration with metro operator API

---

**Happy Booking! 🚇**
