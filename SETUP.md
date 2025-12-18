# 🚀 Setup & Installation Guide

## Step-by-Step Setup Instructions

### Prerequisites
- **Python 3.8+** installed on your system
- **pip** (Python package manager)
- **Git** (optional, for version control)

---

## ⚙️ Installation (Windows, macOS, Linux)

### 1. Create Project Directory
```bash
mkdir metro-smart-book
cd metro-smart-book
```

### 2. Create Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Create Project Files

Create these three files in your directory:

#### File 1: `requirements.txt`
```
streamlit==1.28.1
qrcode==7.4.2
Pillow==10.0.0
python-dateutil==2.8.2
```

#### File 2: `app.py`
[Copy the complete app.py code from above]

#### File 3: `README.md`
[Copy the README.md from above]

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

**Or install individually:**
```bash
pip install streamlit
pip install qrcode[pil]
pip install Pillow
pip install python-dateutil
```

### 5. Verify Installation
```bash
streamlit --version
python -c "import qrcode; print('QRcode installed')"
```

### 6. Run the Application
```bash
streamlit run app.py
```

✅ App will open at: `http://localhost:8501`

---

## 🎯 Verification Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created and activated
- [ ] All dependencies installed without errors
- [ ] `streamlit run app.py` starts successfully
- [ ] Browser opens automatically
- [ ] Booking form displays correctly
- [ ] Can enter passenger details
- [ ] Can navigate through all steps
- [ ] QR codes generate properly

---

## 🆘 Common Issues & Solutions

### Issue: "python: command not found"
**Solution:** 
- Windows: Use `python` instead of `python3`
- Mac/Linux: Check Python installation: `python3 --version`

### Issue: "streamlit: command not found"
**Solution:**
```bash
# Make sure virtual environment is activated
pip install streamlit --upgrade
```

### Issue: "No module named 'qrcode'"
**Solution:**
```bash
pip install qrcode[pil]
```

### Issue: "Port 8501 already in use"
**Solution:**
```bash
streamlit run app.py --server.port 8502
```

### Issue: QR codes not displaying
**Solution:**
```bash
pip install --upgrade Pillow
pip install --upgrade qrcode
```

### Issue: Session state not working
**Solution:**
- Hard refresh browser: `Ctrl+F5` (Windows) or `Cmd+Shift+R` (Mac)
- Clear browser cache
- Use incognito/private window

---

## 📦 File Structure After Setup

```
metro-smart-book/
├── venv/                    # Virtual environment
├── app.py                   # Main application
├── requirements.txt         # Dependencies
├── README.md               # Documentation
└── .gitignore              # Git ignore file
```

---

## 🔄 Running the App

### Every Time You Start:

**Windows:**
```bash
venv\Scripts\activate
streamlit run app.py
```

**macOS/Linux:**
```bash
source venv/bin/activate
streamlit run app.py
```

### Deactivate Virtual Environment:
```bash
deactivate
```

---

## 🌐 Accessing the App

Once running, the app will be available at:
- **Local:** `http://localhost:8501`
- **Network:** `http://YOUR_IP:8501` (for local network access)

### Keyboard Shortcuts
- `C` - Clear cache
- `R` - Rerun script
- `S` - Open settings
- `Q` - Quit

---

## 💾 Saving Your Work

### Using Git (Optional)

**Initialize repo:**
```bash
git init
git add .
git commit -m "Initial commit: Metro Smart Book"
```

**Add to GitHub:**
```bash
git remote add origin https://github.com/username/metro-smart-book.git
git branch -M main
git push -u origin main
```

---

## 🚀 Deployment

### Quick Deployment on Streamlit Cloud

1. Push code to GitHub
2. Visit https://streamlit.io/cloud
3. Click "New app"
4. Select your repo and branch
5. Set main file to `app.py`
6. Deploy!

### Docker Deployment

Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

Build and run:
```bash
docker build -t metro-smart-book .
docker run -p 8501:8501 metro-smart-book
```

---

## 📝 Customization Examples

### Change App Title
```python
st.set_page_config(page_title="Your Metro Name")
```

### Add New Stations
```python
stations = ["Station A", "Station B", "Station C", "Station D"]
```

### Modify Pricing
```python
fare_matrix = {
    ("Station A", "Station B"): 25,  # Your price
}
```

### Change Primary Color
In CSS section, replace `#28a745` with your color:
```css
color: #YOUR_COLOR;
```

---

## 🧪 Testing Checklist

### Basic Flow Test
1. [ ] Load app successfully
2. [ ] Fill booking form
3. [ ] Confirm booking
4. [ ] View payment QR
5. [ ] Simulate payment
6. [ ] Download ticket
7. [ ] View booking history

### Edge Cases
1. [ ] Test with 1 passenger
2. [ ] Test with 10 passengers
3. [ ] Test with/without cab service
4. [ ] Test with empty passenger name
5. [ ] Test with same from/to station
6. [ ] Test back button navigation

---

## 📞 Getting Help

If you encounter issues:

1. **Check Requirements**
   ```bash
   pip list
   ```

2. **Update Packages**
   ```bash
   pip install --upgrade -r requirements.txt
   ```

3. **Check Streamlit Docs**
   https://docs.streamlit.io

4. **Common Commands**
   ```bash
   # Clear cache
   streamlit cache clear
   
   # Run with debug mode
   streamlit run app.py --logger.level=debug
   
   # View available options
   streamlit run --help
   ```

---

## ✨ Pro Tips

1. **For Development:**
   - Use `streamlit run app.py --logger.level=debug` for detailed logs
   - Enable auto-reload: Changes save automatically

2. **For Performance:**
   - Use `@st.cache_data` for expensive computations
   - Minimize re-renders with proper session state

3. **For Security:**
   - Never commit `.env` files with secrets
   - Use environment variables for sensitive data
   - Always validate user input

4. **For Deployment:**
   - Test locally first: `streamlit run app.py`
   - Use Streamlit Cloud for free hosting
   - Monitor app performance in production

---

**Setup Complete! Happy Coding! 🎉**
