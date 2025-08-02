#!/usr/bin/env python3
"""
Test script for the AI model to verify it's working correctly
"""

from ai_model import SkinDiseaseAI
from PIL import Image
import numpy as np

def test_ai_model():
    """Test the AI model with a simple image."""
    
    # Initialize the AI model
    ai_model = SkinDiseaseAI()
    
    # Create a simple test image (red patch to simulate inflammation)
    test_image = Image.new('RGB', (100, 100), color='red')
    
    print("Testing AI model with a simple red image...")
    
    # Test image analysis
    try:
        result = ai_model.analyze(test_image, "red patch on skin")
        print("✅ AI Model Analysis Result:")
        print(f"Confidence: {result.get('confidence', 0)}%")
        print(f"Number of predictions: {len(result.get('predictions', []))}")
        
        for i, pred in enumerate(result.get('predictions', [])):
            print(f"  {i+1}. {pred.get('disease', 'unknown')} - {pred.get('confidence', 0)}%")
        
        if result.get('recommendation'):
            rec = result['recommendation']
            print(f"Recommendation: {rec.get('action', 'unknown')} - {rec.get('message', 'No message')}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing AI model: {str(e)}")
        return False

def test_text_analysis():
    """Test text-only analysis."""
    
    ai_model = SkinDiseaseAI()
    
    print("\nTesting text-only analysis...")
    
    try:
        result = ai_model.analyze_text_only("red itchy rash with bumps")
        print("✅ Text Analysis Result:")
        print(f"Confidence: {result.get('confidence', 0)}%")
        print(f"Number of predictions: {len(result.get('predictions', []))}")
        
        for i, pred in enumerate(result.get('predictions', [])):
            print(f"  {i+1}. {pred.get('disease', 'unknown')} - {pred.get('confidence', 0)}%")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing text analysis: {str(e)}")
        return False

if __name__ == '__main__':
    print("🧪 Testing Skin Disease Detection AI Model")
    print("=" * 50)
    
    # Test image analysis
    image_success = test_ai_model()
    
    # Test text analysis
    text_success = test_text_analysis()
    
    print("\n" + "=" * 50)
    if image_success and text_success:
        print("✅ All tests passed! The AI model is working correctly.")
    else:
        print("❌ Some tests failed. Please check the error messages above.") 