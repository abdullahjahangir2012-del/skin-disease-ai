# 🩺 Skin Disease Detection AI

A beginner-friendly AI system that can detect skin diseases from images and text descriptions, providing diagnoses and treatment recommendations.

## 🌟 Features

- **Image Recognition**: Upload photos of skin conditions for AI analysis
- **Text Analysis**: Describe symptoms in text for AI diagnosis
- **Educational Content**: Learn about common skin conditions
- **Treatment Recommendations**: Get suggested treatments and when to see a doctor
- **User-Friendly Interface**: Simple web app that's easy to use

## 🚀 Quick Start

1. **Install Python** (if you don't have it):
   - Download from [python.org](https://python.org)
   - Make sure to check "Add Python to PATH" during installation

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**:
   ```bash
   python app.py
   ```

4. **Open Your Browser**:
   - Go to: http://localhost:5000
   - Start using the AI!

## 📁 Project Structure

```
skin-disease-ai/
├── app.py                 # Main web application
├── ai_model.py           # AI logic for disease detection
├── skin_database.py      # Database of skin conditions
├── templates/            # Web page templates
│   ├── index.html       # Main page
│   └── result.html      # Results page
├── static/              # CSS, images, and JavaScript
│   ├── style.css        # Styling
│   └── script.js        # Interactive features
├── requirements.txt     # Python packages needed
└── README.md           # This file
```

## 🎯 How It Works

### For Beginners:
1. **You upload a photo** of a skin condition
2. **The AI analyzes** the image using computer vision
3. **You can also describe** symptoms in text
4. **The AI combines** both image and text analysis
5. **You get results** with:
   - Possible conditions
   - Confidence level
   - Treatment recommendations
   - When to see a doctor

### Technical Details:
- Uses **TensorFlow/Keras** for image recognition
- Uses **Natural Language Processing** for text analysis
- **Pre-trained models** for accurate detection
- **Web interface** built with Flask

## ⚠️ Important Disclaimer

**This is an educational tool and should NOT replace professional medical advice.**

- Always consult a healthcare professional for proper diagnosis
- This AI is for learning and preliminary screening only
- Serious skin conditions require medical attention
- The AI may not be 100% accurate

## 🛠️ Customization

You can easily modify this system:
- Add new skin conditions to the database
- Improve the AI model with more training data
- Change the user interface design
- Add more features like symptom tracking

## 📚 Learning Resources

- [Python for Beginners](https://python.org/doc/tutorial/)
- [Machine Learning Basics](https://www.coursera.org/learn/machine-learning)
- [Web Development with Flask](https://flask.palletsprojects.com/)

## 🤝 Contributing

Feel free to improve this project! You can:
- Add more skin conditions
- Improve the AI accuracy
- Enhance the user interface
- Add new features

## 📄 License

This project is open source and available under the MIT License. 