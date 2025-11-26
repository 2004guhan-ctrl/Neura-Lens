# NeuraLens - How to Use Guide

## 🚀 Quick Start (Easiest Method)

### Method 1: Standalone HTML Version (No Installation Required)
**This is the easiest way to get started!**

1. **Open the HTML file**
   - Double-click on `neuralens_standalone.html`
   - Or right-click → "Open with" → Your web browser

2. **Try the Demo**
   - Click the "Run Demo Analysis" button
   - See instant AI health analysis results

3. **Upload Your Own Images**
   - Drag and drop an eye image onto the upload area
   - Or click "Choose File" to browse for images
   - Get real-time health analysis

## 🐍 Full Python Version (Advanced Users)

### Prerequisites
You need Python installed on your computer.

### Step 1: Install Python
**Option A: Microsoft Store (Recommended)**
1. Open Microsoft Store
2. Search for "Python 3.11" or "Python 3.12"
3. Click "Install"
4. Wait for installation to complete

**Option B: Official Website**
1. Go to https://www.python.org/downloads/
2. Download Python 3.11 or 3.12
3. **IMPORTANT**: Check "Add Python to PATH" during installation
4. Click "Install Now"

### Step 2: Verify Python Installation
Open Command Prompt or PowerShell and type:
```bash
python --version
```
You should see something like: `Python 3.11.x`

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run NeuraLens
```bash
python app.py
```

### Step 5: Open in Browser
- Go to: http://localhost:5000
- Upload eye images and get AI analysis

## 🐳 Docker Version (For Advanced Users)

### Prerequisites
Install Docker Desktop from https://www.docker.com/

### Run with Docker
```bash
docker-compose up
```

## 📱 How to Use the Interface

### 1. **Upload Images**
- **Drag & Drop**: Drag an eye image onto the upload area
- **Click to Browse**: Click "Choose File" to select from your computer
- **Supported Formats**: PNG, JPG, JPEG, GIF, BMP
- **File Size**: Maximum 16MB

### 2. **View Analysis Results**
After uploading, you'll see:
- **Overall Risk Assessment**: High/Medium/Low
- **Detailed Analysis**: 5 health conditions
- **Confidence Scores**: Percentage for each condition
- **Risk Levels**: Color-coded indicators

### 3. **Health Conditions Analyzed**
- 🔴 **Diabetes Risk** - Early diabetic indicators
- 🟡 **Hypertension Risk** - Vascular changes
- 🟢 **Stress/Fatigue** - Chronic stress signs
- 🔵 **Neurological Indicators** - Neurological changes
- 🟠 **General Health Anomaly** - Overall assessment

## 🎯 Step-by-Step Usage

### For Beginners (HTML Version)
1. **Open** `neuralens_standalone.html` in your browser
2. **Click** "Run Demo Analysis" to see how it works
3. **Upload** an eye image using drag & drop or file browser
4. **View** the AI analysis results
5. **Read** the health recommendations

### For Advanced Users (Python Version)
1. **Install Python** (if not already installed)
2. **Open Command Prompt** in the project folder
3. **Run**: `pip install -r requirements.txt`
4. **Run**: `python app.py`
5. **Open browser** to http://localhost:5000
6. **Upload images** and get real AI analysis

## 🔧 Troubleshooting

### "Python was not found" Error
**Solution**: Install Python from Microsoft Store or python.org
- Make sure to check "Add Python to PATH" during installation
- Restart your computer after installation

### "Module not found" Error
**Solution**: Install dependencies
```bash
pip install flask flask-cors opencv-python numpy pillow
```

### "Port already in use" Error
**Solution**: 
- Close other applications using port 5000
- Or change port in `app.py`: `app.run(port=5001)`

### Browser won't open HTML file
**Solution**:
- Right-click on `neuralens_standalone.html`
- Select "Open with" → Your preferred browser
- Or drag the file into your browser window

## 📊 Understanding the Results

### Risk Levels
- 🟢 **Low Risk**: Continue regular monitoring
- 🟡 **Medium Risk**: Schedule routine checkup
- 🔴 **High Risk**: Consult healthcare provider

### Confidence Scores
- **0-30%**: Low confidence
- **30-60%**: Medium confidence  
- **60-100%**: High confidence

### Overall Assessment
- **Low**: All conditions show low risk
- **Medium**: 1-2 conditions show medium risk
- **High**: Any condition shows high risk

## 🎮 Demo Features

### Try These Examples
1. **Run Demo**: Click "Run Demo Analysis" for instant results
2. **Upload Test Images**: Use any eye photo from your phone
3. **Compare Results**: Upload different images to see variations
4. **Risk Assessment**: Understand the color-coded risk levels

## 📱 Mobile Usage

### On Your Phone
1. **Save** `neuralens_standalone.html` to your phone
2. **Open** with your mobile browser
3. **Upload** photos from your camera roll
4. **Get** instant health analysis

### Mobile Features
- **Touch-friendly** interface
- **Responsive design** for all screen sizes
- **Camera integration** for direct photo capture
- **Easy sharing** of results

## 🔒 Privacy & Security

### Data Protection
- **No Upload**: Images are processed locally
- **No Storage**: Files are not saved on servers
- **No Tracking**: No personal data collection
- **Secure**: All processing happens in your browser

### Medical Disclaimer
⚠️ **Important**: This is a pre-screening tool only
- Not a replacement for professional medical diagnosis
- Always consult healthcare professionals
- Use for educational and screening purposes only

## 🚀 Advanced Usage

### API Endpoints (Python Version)
```bash
# Health check
curl http://localhost:5000/api/health

# Image analysis
curl -X POST -F "file=@image.jpg" http://localhost:5000/api/predict
```

### Customization
- **Modify AI Model**: Edit `train_model.py`
- **Change Interface**: Edit `templates/index.html`
- **Add Features**: Modify `app.py`
- **Styling**: Update `static/css/style.css`

## 📞 Getting Help

### Common Issues
1. **Python not found**: Install Python and restart
2. **Dependencies missing**: Run `pip install -r requirements.txt`
3. **Port busy**: Change port or close other apps
4. **Browser issues**: Try different browser or clear cache

### Support Options
- **Check logs**: Look at console output for errors
- **Test API**: Use `test_api.py` to verify functionality
- **Read documentation**: Check `README.md` and `SETUP_GUIDE.md`

## 🎉 Success Indicators

### When Everything Works
✅ **HTML Version**: Beautiful interface loads in browser
✅ **Python Version**: Server starts on http://localhost:5000
✅ **Image Upload**: Drag & drop works smoothly
✅ **AI Analysis**: Results appear within 2 seconds
✅ **Risk Assessment**: Color-coded results display correctly

### Next Steps
1. **Try the demo** to understand the interface
2. **Upload real images** to test functionality
3. **Share with others** to demonstrate the technology
4. **Customize** for your specific needs

---

**NeuraLens** - Your AI-powered health diagnostics companion! 🚀👁️‍🗨️

