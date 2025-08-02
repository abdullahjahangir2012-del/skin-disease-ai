#!/usr/bin/env python3
"""
Test script for enhanced cancer detection capabilities
"""

from ai_model import SkinDiseaseAI
from PIL import Image
import numpy as np

def test_cancer_detection():
    """Test the enhanced cancer detection capabilities."""
    
    print("🩺 Enhanced Skin Cancer Detection AI - Test")
    print("=" * 50)
    
    # Initialize the AI model
    ai = SkinDiseaseAI()
    
    # Test 1: Text-based cancer detection
    print("\n📝 Test 1: Text-based Cancer Detection")
    print("-" * 40)
    
    test_descriptions = [
        "I have a dark mole that's asymmetric with irregular borders and has been growing",
        "There's a pearly waxy bump on my face that won't heal",
        "I noticed a scaly red patch that's rough and crusty",
        "I have a small pimple on my forehead"
    ]
    
    for i, description in enumerate(test_descriptions, 1):
        print(f"\nTest {i}: '{description}'")
        result = ai.analyze_text_only(description)
        
        if result['predictions']:
            for pred in result['predictions']:
                disease = pred['disease']
                confidence = pred['confidence']
                is_cancer = disease in ['melanoma', 'basal_cell_carcinoma', 'squamous_cell_carcinoma', 'actinic_keratosis']
                
                cancer_icon = "⚠️" if is_cancer else "✅"
                print(f"  {cancer_icon} {disease}: {confidence}% confidence")
        else:
            print("  ❓ No specific condition detected")
    
    # Test 2: Create a synthetic test image for melanoma detection
    print("\n🖼️ Test 2: Image-based Cancer Detection (Synthetic)")
    print("-" * 40)
    
    # Create a synthetic melanoma-like image
    # Dark, irregular shape with color variation
    img_size = 200
    test_image = np.ones((img_size, img_size, 3), dtype=np.uint8) * 200  # Light skin background
    
    # Add a dark, irregular lesion
    center_x, center_y = img_size // 2, img_size // 2
    
    for y in range(img_size):
        for x in range(img_size):
            # Create irregular dark area
            distance = np.sqrt((x - center_x)**2 + (y - center_y)**2)
            if distance < 30 + 10 * np.sin(x * 0.1) * np.cos(y * 0.1):  # Irregular border
                # Dark brown/black with some variation
                intensity = 30 + np.random.randint(-10, 10)
                test_image[y, x] = [intensity, intensity//2, intensity//3]
    
    # Convert to PIL Image
    pil_image = Image.fromarray(test_image)
    
    print("Analyzing synthetic melanoma-like image...")
    result = ai.analyze(pil_image, "dark irregular mole with uneven borders")
    
    if result['predictions']:
        print("\nResults:")
        for pred in result['predictions']:
            disease = pred['disease']
            confidence = pred['confidence']
            is_cancer = pred.get('is_cancer', False)
            
            cancer_icon = "⚠️ CANCER" if is_cancer else "✅"
            print(f"  {cancer_icon} {disease}: {confidence}% confidence")
        
        # Show recommendation
        if 'recommendation' in result:
            rec = result['recommendation']
            print(f"\n🎯 Recommendation:")
            print(f"  Action: {rec['action']}")
            print(f"  Urgency: {rec['urgency']}")
            print(f"  Cancer Risk: {rec['cancer_risk']}")
            print(f"  Message: {rec['message']}")
            
            if 'specific_advice' in rec:
                print(f"  Specific Advice:")
                for advice in rec['specific_advice']:
                    print(f"    • {advice}")
    else:
        print("❓ No conditions detected in image")
    
    # Test 3: Show enhanced features
    print("\n🔬 Test 3: Enhanced Cancer Detection Features")
    print("-" * 40)
    
    print("✅ Enhanced Cancer Types Detected:")
    cancer_types = ['melanoma', 'basal_cell_carcinoma', 'squamous_cell_carcinoma', 'actinic_keratosis']
    for cancer in cancer_types:
        if cancer in ai.diseases:
            info = ai.diseases[cancer]
            severity = info.get('severity', 'unknown')
            cancer_type = info.get('cancer_type', 'unknown')
            print(f"  • {cancer.replace('_', ' ').title()}: {severity} ({cancer_type})")
    
    print("\n✅ ABCDE Criteria Analysis:")
    abcde_criteria = ['Asymmetry', 'Border Irregularity', 'Color Variation', 'Diameter', 'Evolution']
    for criterion in abcde_criteria:
        print(f"  • {criterion}")
    
    print("\n✅ Enhanced Color Detection:")
    cancer_colors = ['brown_melanoma', 'black_melanoma', 'pink_basal', 'pearly_white']
    for color in cancer_colors:
        if color in ai.color_ranges:
            print(f"  • {color.replace('_', ' ').title()}")
    
    print("\n✅ Cancer-Specific Recommendations:")
    recommendation_types = ['emergency_dermatologist', 'urgent_dermatologist', 'consult_dermatologist']
    for rec_type in recommendation_types:
        print(f"  • {rec_type.replace('_', ' ').title()}")

if __name__ == "__main__":
    test_cancer_detection() 