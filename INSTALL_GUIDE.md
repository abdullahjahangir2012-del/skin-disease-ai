# 🚀 Installation Guide - Skin Disease Detection AI

## Step 1: Install Python

### Option A: Download from Python.org (Recommended)
1. Go to [python.org/downloads](https://python.org/downloads)
2. Click "Download Python" (latest version, e.g., 3.11 or 3.12)
3. **IMPORTANT**: During installation, check "Add Python to PATH"
4. Complete the installation

### Option B: Install from Microsoft Store
1. Open Microsoft Store
2. Search for "Python"
3. Install the latest version (e.g., Python 3.11 or 3.12)

### Verify Installation
Open Command Prompt or PowerShell and type:
```bash
python --version
```
You should see something like "Python 3.11.0"

## Step 2: Install Dependencies

1. Open Command Prompt or PowerShell
2. Navigate to your project folder:
   ```bash
   cd C:\Users\DELL\skin-disease-ai
   ```
3. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Step 3: Run the Application

1. In the same terminal, run:
   ```bash
   python app.py
   ```
2. You should see:
   ```
   🚀 Starting Skin Disease Detection AI...
   📱 Open your browser and go to: http://localhost:5000
   ⚠️  Remember: This is for educational purposes only!
   🏥 Always consult a healthcare professional for proper diagnosis.
   ```

3. Open your web browser and go to: **http://localhost:5000**

## Troubleshooting

### If Python is not found:
- Make sure you checked "Add Python to PATH" during installation
- Try restarting your terminal/command prompt
- Try using `py` instead of `python`

### If pip install fails:
- Try: `python -m pip install -r requirements.txt`
- Make sure you have internet connection
- Some packages might take a few minutes to download

### If the app doesn't start:
- Make sure no other application is using port 5000
- Try a different port by editing `app.py` and changing the port number

## Features Available

✅ **Image Upload**: Upload photos of skin conditions
✅ **Text Analysis**: Describe symptoms in text
✅ **AI Analysis**: Get predictions with confidence scores
✅ **Educational Content**: Learn about skin diseases
✅ **Treatment Recommendations**: Get guidance on next steps
✅ **Responsive Design**: Works on desktop and mobile

## Important Notes

⚠️ **This is an educational tool only**
- Always consult healthcare professionals for proper diagnosis
- The AI is for learning and preliminary screening
- Serious conditions require immediate medical attention

## Need Help?

If you encounter any issues:
1. Check that Python is properly installed
2. Make sure all dependencies are installed
3. Try restarting your computer
4. Check the error messages for specific issues

## Next Steps

Once the app is running:
1. Upload a skin condition image
2. Add optional text description
3. Get AI analysis results
4. Browse disease information
5. Learn about treatments and prevention

Enjoy exploring the Skin Disease Detection AI! 🩺 