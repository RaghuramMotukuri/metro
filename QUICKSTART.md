# ⚡ Quick Start (2 Minutes)

## 🎯 The Fastest Way to Get Running

### Step 1: Copy-Paste (1 minute)

1. Create folder: `metro-smart-book`
2. Create 3 files inside:
   - `app.py` (copy from above)
   - `requirements.txt` (copy from above)
   - `streamlit_config.toml` (copy from above)

### Step 2: Install (30 seconds)

```bash
cd metro-smart-book
pip install -r requirements.txt
```

### Step 3: Run (30 seconds)

```bash
streamlit run app.py
```

✅ **Done!** Open `http://localhost:8501`

---

## 📝 One-Liner Installation

```bash
mkdir metro-smart-book && cd metro-smart-book && pip install streamlit qrcode[pil] && streamlit run app.py
```

---

## 🎮 Test the App

1. **Fill Form**
   - Name: "John Doe"
   - From: "Ameerpet"
   - To: "Hitech City"
   - Passengers: 2
   - Enable Cab: ✓
   - Drop Location: "Mindspace"

2. **Click "Confirm & Pay"**

3. **See Payment QR** - Try scanning with phone

4. **Click "Payment Done"** - Simulates payment

5. **Get Digital Ticket** - Download as PNG

6. **Done!** ✅

---

## 🔧 Troubleshooting (If Issues)

### QR Not Working?
```bash
pip install --upgrade Pillow
```

### Port Error?
```bash
streamlit run app.py --server.port 8502
```

### Module Missing?
```bash
pip install streamlit qrcode[pil] Pillow python-dateutil
```

---

## 🚀 Next Steps

1. **Customize:** Edit stations, colors, pricing in `app.py`
2. **Deploy:** Push to GitHub → Streamlit Cloud
3. **Database:** Add SQLite/PostgreSQL for persistence
4. **Payment:** Integrate Razorpay for real payments

---

## 📂 File Structure

```
metro-smart-book/
├── app.py                    ← Main app
├── requirements.txt          ← Dependencies
├── streamlit_config.toml     ← Settings
└── README.md                 ← Full docs
```

---

## 💡 Useful Commands

```bash
# Run with debug
streamlit run app.py --logger.level=debug

# Clear cache
streamlit cache clear

# Run on different port
streamlit run app.py --server.port 8502

# Get Streamlit version
streamlit version
```

---

## ✨ Key Features Working Now

✅ Complete booking flow  
✅ Dynamic pricing  
✅ UPI QR codes  
✅ Digital tickets  
✅ Download tickets  
✅ Booking history  
✅ Mobile responsive  
✅ Professional UI  

---

## 🎓 Learning Path

1. Run app locally
2. Customize colors and stations
3. Update pricing matrix
4. Deploy to Streamlit Cloud
5. Add database integration
6. Integrate real payment gateway

---

**You're all set! Enjoy building! 🚇**

Questions? Check `SETUP.md` or `DOCUMENTATION.md`
