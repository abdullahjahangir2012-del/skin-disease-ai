#!/usr/bin/env python3
"""
SKINALYZE - Enhanced AI-Powered Skin Analysis
Handles image processing and text analysis for skin disease detection with advanced cancer detection capabilities.
"""

import numpy as np
import cv2
from PIL import Image
import re
from collections import Counter
import random
import math

class SkinDiseaseAI:
    """Enhanced AI system for detecting skin diseases and cancers from images and text."""
    
    def __init__(self):
        """Initialize the AI model with comprehensive disease and cancer knowledge."""
        self.diseases = {
            # Skin Cancers
            'melanoma': {
                'keywords': ['mole', 'dark', 'asymmetric', 'irregular', 'border', 'growing', 'changing', 'black', 'brown', 'uneven', 'diameter', 'evolution'],
                'symptoms': ['irregular mole', 'dark spot', 'changing appearance', 'asymmetric shape', 'uneven borders', 'large diameter', 'evolving lesion'],
                'severity': 'severe_cancer',
                'cancer_type': 'melanoma',
                'abcde_criteria': ['asymmetry', 'border_irregularity', 'color_variation', 'diameter_large', 'evolution'],
                'risk_factors': ['family history', 'fair skin', 'sun exposure', 'multiple moles'],
                'warning_signs': ['new mole', 'changing mole', 'asymmetric shape', 'irregular borders', 'multiple colors', 'large size', 'evolution']
            },
            'basal_cell_carcinoma': {
                'keywords': ['pearly', 'waxy', 'bump', 'nodule', 'ulcer', 'crust', 'bleeding', 'non-healing', 'shiny', 'translucent'],
                'symptoms': ['pearly bump', 'waxy nodule', 'non-healing sore', 'crusty lesion', 'bleeding spot'],
                'severity': 'severe_cancer',
                'cancer_type': 'basal_cell',
                'abcde_criteria': ['asymmetry', 'border_irregularity', 'color_variation', 'diameter_large', 'evolution'],
                'risk_factors': ['sun exposure', 'fair skin', 'age', 'family history'],
                'warning_signs': ['pearly appearance', 'waxy texture', 'non-healing sore', 'crusting', 'bleeding']
            },
            'squamous_cell_carcinoma': {
                'keywords': ['scaly', 'crusty', 'red', 'firm', 'nodule', 'ulcer', 'non-healing', 'bleeding', 'rough', 'wart-like'],
                'symptoms': ['scaly red patch', 'crusty sore', 'firm nodule', 'non-healing ulcer', 'rough lesion'],
                'severity': 'severe_cancer',
                'cancer_type': 'squamous_cell',
                'abcde_criteria': ['asymmetry', 'border_irregularity', 'color_variation', 'diameter_large', 'evolution'],
                'risk_factors': ['sun exposure', 'fair skin', 'age', 'immune suppression'],
                'warning_signs': ['scaly patch', 'crusty sore', 'firm nodule', 'non-healing ulcer']
            },
            'actinic_keratosis': {
                'keywords': ['scaly', 'rough', 'crusty', 'red', 'brown', 'pre-cancerous', 'sun-damaged', 'dry', 'sandpaper'],
                'symptoms': ['scaly rough patch', 'crusty lesion', 'red or brown spot', 'sun-damaged skin'],
                'severity': 'pre_cancer',
                'cancer_type': 'pre_cancerous',
                'abcde_criteria': ['asymmetry', 'border_irregularity', 'color_variation', 'diameter_large', 'evolution'],
                'risk_factors': ['sun exposure', 'fair skin', 'age', 'outdoor work'],
                'warning_signs': ['rough patch', 'scaly texture', 'sun-damaged appearance']
            },
            
            # Non-Cancerous Conditions
            'acne': {
                'keywords': ['pimple', 'zit', 'blackhead', 'whitehead', 'cyst', 'red bump', 'inflamed'],
                'symptoms': ['red bumps', 'whiteheads', 'blackheads', 'inflammation', 'painful'],
                'severity': 'mild_to_moderate',
                'risk_factors': ['hormonal changes', 'stress', 'diet', 'skincare products'],
                'warning_signs': ['severe inflammation', 'cystic acne', 'scarring']
            },
            'eczema': {
                'keywords': ['itchy', 'red', 'dry', 'scaly', 'rash', 'patches', 'flaky'],
                'symptoms': ['itching', 'redness', 'dry skin', 'scaling', 'cracking'],
                'severity': 'moderate',
                'risk_factors': ['allergies', 'family history', 'dry skin', 'stress'],
                'warning_signs': ['severe itching', 'infection', 'widespread rash']
            },
            'psoriasis': {
                'keywords': ['silver', 'scales', 'thick', 'red', 'patches', 'plaques', 'itchy'],
                'symptoms': ['silver scales', 'thick patches', 'redness', 'itching'],
                'severity': 'moderate_to_severe',
                'risk_factors': ['family history', 'stress', 'infection', 'medications'],
                'warning_signs': ['joint pain', 'severe scaling', 'infection']
            },
            'dermatitis': {
                'keywords': ['contact', 'allergic', 'irritation', 'red', 'itchy', 'rash'],
                'symptoms': ['redness', 'itching', 'irritation', 'swelling'],
                'severity': 'mild_to_moderate',
                'risk_factors': ['allergies', 'irritants', 'sensitive skin'],
                'warning_signs': ['severe reaction', 'infection', 'widespread rash']
            },
            'rosacea': {
                'keywords': ['redness', 'flushing', 'bumps', 'visible blood vessels', 'nose', 'cheeks'],
                'symptoms': ['facial redness', 'flushing', 'bumps', 'visible blood vessels'],
                'severity': 'moderate',
                'risk_factors': ['fair skin', 'age', 'family history', 'triggers'],
                'warning_signs': ['eye involvement', 'thickening skin', 'severe redness']
            },
            'vitiligo': {
                'keywords': ['white', 'patches', 'loss of color', 'depigmentation', 'light spots'],
                'symptoms': ['white patches', 'loss of skin color', 'light spots'],
                'severity': 'mild',
                'risk_factors': ['autoimmune disease', 'family history', 'stress'],
                'warning_signs': ['rapid spread', 'cosmetic concerns']
            },
            'hives': {
                'keywords': ['welts', 'raised', 'itchy', 'red', 'swelling', 'allergic reaction'],
                'symptoms': ['raised welts', 'itching', 'redness', 'swelling'],
                'severity': 'mild_to_moderate',
                'risk_factors': ['allergies', 'medications', 'infections'],
                'warning_signs': ['difficulty breathing', 'swelling', 'anaphylaxis']
            },
            'normal_skin': {
                'keywords': ['normal', 'healthy', 'clear', 'smooth'],
                'symptoms': ['no visible abnormalities'],
                'severity': 'none',
                'risk_factors': [],
                'warning_signs': []
            }
        }
        
        # Enhanced color ranges for cancer detection (in HSV)
        self.color_ranges = {
            'red_inflammation': [(0, 50, 50), (10, 255, 255)],      # Red
            'dark_spots': [(0, 0, 0), (180, 255, 100)],            # Dark
            'white_patches': [(0, 0, 200), (180, 30, 255)],        # Light
            'yellow_scales': [(20, 100, 100), (30, 255, 255)],     # Yellow
            'brown_melanoma': [(10, 50, 50), (20, 255, 255)],      # Brown
            'black_melanoma': [(0, 0, 0), (180, 255, 50)],         # Black
            'pink_basal': [(0, 30, 150), (10, 100, 255)],          # Pink
            'pearly_white': [(0, 0, 180), (180, 50, 255)],         # Pearly
            'blue_gray': [(100, 50, 50), (130, 255, 255)],         # Blue-gray
            'purple_lesion': [(130, 50, 50), (160, 255, 255)],     # Purple
            'orange_lesion': [(10, 100, 100), (20, 255, 255)],     # Orange
            'tan_lesion': [(15, 30, 100), (25, 150, 200)]          # Tan
        }
        
        # Enhanced texture patterns
        self.texture_patterns = {
            'smooth': {'roughness_threshold': 0.1, 'smoothness_threshold': 0.8},
            'rough': {'roughness_threshold': 0.3, 'smoothness_threshold': 0.4},
            'scaly': {'roughness_threshold': 0.5, 'smoothness_threshold': 0.2},
            'crusty': {'roughness_threshold': 0.7, 'smoothness_threshold': 0.1},
            'pearly': {'roughness_threshold': 0.2, 'smoothness_threshold': 0.7},
            'waxy': {'roughness_threshold': 0.15, 'smoothness_threshold': 0.75}
        }
        
        # ABCDE criteria thresholds for melanoma detection
        self.abcde_thresholds = {
            'asymmetry_threshold': 0.3,      # Asymmetry score threshold
            'border_irregularity_threshold': 0.4,  # Border irregularity threshold
            'color_variation_threshold': 0.25,     # Color variation threshold
            'diameter_threshold': 6.0,       # Diameter in mm (6mm = pencil eraser)
            'evolution_threshold': 0.3       # Change detection threshold
        }
    
    def analyze(self, image, description=''):
        """
        Analyze both image and text description.
        
        Args:
            image: PIL Image object
            description: Text description of symptoms
            
        Returns:
            dict: Analysis results with predictions and confidence
        """
        # Analyze image
        image_results = self._analyze_image(image)
        
        # Analyze text
        text_results = self._analyze_text(description) if description else {}
        
        # Combine results
        combined_results = self._combine_analysis(image_results, text_results)
        
        return combined_results
    
    def analyze_text_only(self, description):
        """
        Analyze text description only.
        
        Args:
            description: Text description of symptoms
            
        Returns:
            dict: Text analysis results
        """
        return self._analyze_text(description)
    
    def _analyze_image(self, image):
        """Analyze image for skin conditions with enhanced cancer detection."""
        try:
            # Convert PIL image to OpenCV format
            image_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
            
            # Convert to HSV for better color analysis
            hsv = cv2.cvtColor(image_cv, cv2.COLOR_BGR2HSV)
            
            # Analyze different aspects
            color_analysis = self._analyze_colors(hsv)
            texture_analysis = self._analyze_texture(image_cv)
            shape_analysis = self._analyze_shapes(image_cv)
            
            # Enhanced cancer detection analysis
            cancer_analysis = self._analyze_cancer_indicators(image_cv, hsv)
            abcde_analysis = self._analyze_abcde_criteria(image_cv)
            
            # Combine image analysis results
            image_predictions = []
            cancer_scores = {}
            detection_reasons = {}
            
            # Enhanced color-based predictions for cancer detection with detailed reasoning
            melanoma_score = 0
            melanoma_reasons = []
            
            if color_analysis['brown_melanoma'] > 0.03:
                melanoma_score += color_analysis['brown_melanoma'] * 2
                melanoma_reasons.append(f"Brown pigmentation detected ({color_analysis['brown_melanoma']:.2f})")
            
            if color_analysis['black_melanoma'] > 0.02:
                melanoma_score += color_analysis['black_melanoma'] * 3
                melanoma_reasons.append(f"Black pigmentation detected ({color_analysis['black_melanoma']:.2f})")
            
            if color_analysis['blue_gray'] > 0.05:
                melanoma_score += color_analysis['blue_gray'] * 1.5
                melanoma_reasons.append(f"Blue-gray coloration detected ({color_analysis['blue_gray']:.2f})")
            
            if melanoma_score > 0.1:
                cancer_scores['melanoma'] = melanoma_score
                image_predictions.append('melanoma')
                detection_reasons['melanoma'] = melanoma_reasons
            
            # Basal cell carcinoma detection
            basal_score = 0
            basal_reasons = []
            
            if color_analysis['pink_basal'] > 0.08:
                basal_score += color_analysis['pink_basal'] * 1.5
                basal_reasons.append(f"Pink coloration detected ({color_analysis['pink_basal']:.2f})")
            
            if color_analysis['pearly_white'] > 0.06:
                basal_score += color_analysis['pearly_white'] * 2
                basal_reasons.append(f"Pearly white appearance detected ({color_analysis['pearly_white']:.2f})")
            
            if texture_analysis.get('pearly', 0) > 0.4:
                basal_score += texture_analysis['pearly'] * 1.2
                basal_reasons.append(f"Pearly texture detected ({texture_analysis['pearly']:.2f})")
            
            if basal_score > 0.15:
                cancer_scores['basal_cell_carcinoma'] = basal_score
                image_predictions.append('basal_cell_carcinoma')
                detection_reasons['basal_cell_carcinoma'] = basal_reasons
            
            # Squamous cell carcinoma detection
            squamous_score = 0
            squamous_reasons = []
            
            if color_analysis['red_inflammation'] > 0.12:
                squamous_score += color_analysis['red_inflammation'] * 1.3
                squamous_reasons.append(f"Red inflammation detected ({color_analysis['red_inflammation']:.2f})")
            
            if color_analysis['orange_lesion'] > 0.05:
                squamous_score += color_analysis['orange_lesion'] * 1.1
                squamous_reasons.append(f"Orange coloration detected ({color_analysis['orange_lesion']:.2f})")
            
            if texture_analysis['roughness'] > 0.4:
                squamous_score += texture_analysis['roughness'] * 1.2
                squamous_reasons.append(f"Rough texture detected ({texture_analysis['roughness']:.2f})")
            
            if squamous_score > 0.18:
                cancer_scores['squamous_cell_carcinoma'] = squamous_score
                image_predictions.append('squamous_cell_carcinoma')
                detection_reasons['squamous_cell_carcinoma'] = squamous_reasons
            
            # Actinic keratosis detection
            ak_score = 0
            ak_reasons = []
            
            if color_analysis['yellow_scales'] > 0.06:
                ak_score += color_analysis['yellow_scales'] * 1.4
                ak_reasons.append(f"Yellow scaling detected ({color_analysis['yellow_scales']:.2f})")
            
            if color_analysis['tan_lesion'] > 0.08:
                ak_score += color_analysis['tan_lesion'] * 1.1
                ak_reasons.append(f"Tan coloration detected ({color_analysis['tan_lesion']:.2f})")
            
            if texture_analysis['roughness'] > 0.5:
                ak_score += texture_analysis['roughness'] * 1.3
                ak_reasons.append(f"Rough scaly texture detected ({texture_analysis['roughness']:.2f})")
            
            if ak_score > 0.12:
                cancer_scores['actinic_keratosis'] = ak_score
                image_predictions.append('actinic_keratosis')
                detection_reasons['actinic_keratosis'] = ak_reasons
            
            # Non-cancerous conditions with enhanced detection
            if color_analysis['red_inflammation'] > 0.15:
                if texture_analysis['roughness'] > 0.3:
                    image_predictions.extend(['psoriasis', 'eczema'])
                    detection_reasons['psoriasis'] = [f"Red inflammation ({color_analysis['red_inflammation']:.2f}) with rough texture ({texture_analysis['roughness']:.2f})"]
                    detection_reasons['eczema'] = [f"Red inflammation ({color_analysis['red_inflammation']:.2f}) with rough texture ({texture_analysis['roughness']:.2f})"]
                else:
                    image_predictions.extend(['acne', 'dermatitis', 'rosacea'])
                    detection_reasons['acne'] = [f"Red inflammation detected ({color_analysis['red_inflammation']:.2f})"]
                    detection_reasons['dermatitis'] = [f"Red inflammation detected ({color_analysis['red_inflammation']:.2f})"]
                    detection_reasons['rosacea'] = [f"Red inflammation detected ({color_analysis['red_inflammation']:.2f})"]
            
            if color_analysis['white_patches'] > 0.12:
                image_predictions.append('vitiligo')
                detection_reasons['vitiligo'] = [f"White patches detected ({color_analysis['white_patches']:.2f})"]
            
            if color_analysis['purple_lesion'] > 0.08:
                image_predictions.append('hives')
                detection_reasons['hives'] = [f"Purple/red welts detected ({color_analysis['purple_lesion']:.2f})"]
            
            # Enhanced texture-based predictions
            if texture_analysis.get('scaly', 0) > 0.4:
                if 'psoriasis' not in image_predictions:
                    image_predictions.append('psoriasis')
                    detection_reasons['psoriasis'] = [f"Scaly texture detected ({texture_analysis['scaly']:.2f})"]
            
            if texture_analysis.get('crusty', 0) > 0.3:
                if 'eczema' not in image_predictions:
                    image_predictions.append('eczema')
                    detection_reasons['eczema'] = [f"Crusty texture detected ({texture_analysis['crusty']:.2f})"]
            
            # Enhanced shape-based predictions
            if shape_analysis['circular_lesions'] > 0:
                if 'acne' not in image_predictions:
                image_predictions.append('acne')
                     detection_reasons['acne'] = [f"Circular lesions detected ({shape_analysis['circular_lesions']})"]
            
            if shape_analysis['irregular_shapes'] > 0:
                if 'melanoma' not in cancer_scores:
                    cancer_scores['melanoma'] = shape_analysis['irregular_shapes'] * 0.5
                image_predictions.append('melanoma')
                    detection_reasons['melanoma'] = [f"Irregular shape detected ({shape_analysis['irregular_shapes']})"]
            
            # Apply ABCDE criteria for melanoma with detailed scoring
            if abcde_analysis['total_score'] > 1.2:
                abcde_reasons = []
                if abcde_analysis['asymmetry'] > 0.3:
                    abcde_reasons.append(f"Asymmetry score: {abcde_analysis['asymmetry']:.2f}")
                if abcde_analysis['border_irregularity'] > 0.3:
                    abcde_reasons.append(f"Border irregularity: {abcde_analysis['border_irregularity']:.2f}")
                if abcde_analysis['color_variation'] > 0.3:
                    abcde_reasons.append(f"Color variation: {abcde_analysis['color_variation']:.2f}")
                if abcde_analysis['diameter_large'] > 0.3:
                    abcde_reasons.append(f"Large diameter: {abcde_analysis['diameter_large']:.2f}")
                if abcde_analysis['evolution'] > 0.3:
                    abcde_reasons.append(f"Evolution signs: {abcde_analysis['evolution']:.2f}")
                
                if 'melanoma' in cancer_scores:
                    cancer_scores['melanoma'] *= 2.0
                    if 'melanoma' in detection_reasons:
                        detection_reasons['melanoma'].extend(abcde_reasons)
                    else:
                        detection_reasons['melanoma'] = abcde_reasons
                else:
                    cancer_scores['melanoma'] = abcde_analysis['total_score'] * 0.6
                    image_predictions.append('melanoma')
                    detection_reasons['melanoma'] = abcde_reasons
            
            # Apply cancer-specific analysis
            for cancer_type, score in cancer_analysis.items():
                if cancer_type in cancer_scores:
                    cancer_scores[cancer_type] *= score
                else:
                    cancer_scores[cancer_type] = score
                    image_predictions.append(cancer_type)
                    detection_reasons[cancer_type] = [f"Cancer indicator score: {score:.2f}"]
            
            # Count predictions and calculate confidence
            prediction_counts = Counter(image_predictions)
            total_predictions = len(image_predictions)
            
            results = {
                'predictions': [],
                'confidence': 0.0,
                'image_analysis': {
                    'colors': color_analysis,
                    'texture': texture_analysis,
                    'shapes': shape_analysis,
                    'cancer_analysis': cancer_analysis,
                    'abcde_analysis': abcde_analysis,
                    'detection_reasons': detection_reasons
                }
            }
            
            if total_predictions > 0:
                # Prioritize cancer predictions
                for disease, count in prediction_counts.most_common(5):
                    # Base confidence from prediction frequency
                    base_confidence = (count / total_predictions) * 60  # Base 60% max
                    
                    # Boost confidence for cancer types
                    if disease in cancer_scores:
                        cancer_boost = min(cancer_scores[disease] * 100, 40)  # Up to 40% boost
                        confidence = min(base_confidence + cancer_boost, 95.0)
                    else:
                        confidence = min(base_confidence, 85.0)
                    
                    # Ensure minimum confidence for detected conditions
                    confidence = max(confidence, 25.0)
                    
                    results['predictions'].append({
                        'disease': disease,
                        'confidence': round(confidence, 2),
                        'source': 'image_analysis',
                        'is_cancer': disease in ['melanoma', 'basal_cell_carcinoma', 'squamous_cell_carcinoma', 'actinic_keratosis'],
                        'detection_reasons': detection_reasons.get(disease, [])
                    })
                
                results['confidence'] = round(max(p['confidence'] for p in results['predictions']), 2)
            else:
                # Fallback: provide general analysis based on color patterns
                if color_analysis['red_inflammation'] > 0.08:
                    results['predictions'].append({
                        'disease': 'dermatitis',
                        'confidence': 30.0,
                        'source': 'image_analysis',
                        'is_cancer': False,
                        'detection_reasons': [f"Red inflammation detected ({color_analysis['red_inflammation']:.2f})"]
                    })
                elif color_analysis['white_patches'] > 0.04:
                    results['predictions'].append({
                        'disease': 'vitiligo',
                        'confidence': 25.0,
                        'source': 'image_analysis',
                        'is_cancer': False,
                        'detection_reasons': [f"White patches detected ({color_analysis['white_patches']:.2f})"]
                    })
                else:
                    results['predictions'].append({
                        'disease': 'normal_skin',
                        'confidence': 20.0,
                        'source': 'image_analysis',
                        'is_cancer': False,
                        'detection_reasons': ["No significant abnormalities detected"]
                    })
                
                results['confidence'] = 20.0
            
            return results
            
        except Exception as e:
            return {
                'predictions': [],
                'confidence': 0.0,
                'error': f'Image analysis error: {str(e)}'
            }
    
    def _analyze_colors(self, hsv_image):
        """Analyze colors in the image."""
        color_scores = {}
        
        for color_name, (lower, upper) in self.color_ranges.items():
            # Create mask for color range
            mask = cv2.inRange(hsv_image, np.array(lower), np.array(upper))
            
            # Calculate percentage of pixels in this color range
            total_pixels = hsv_image.shape[0] * hsv_image.shape[1]
            color_pixels = cv2.countNonZero(mask)
            color_scores[color_name] = color_pixels / total_pixels
        
        return color_scores
    
    def _analyze_texture(self, image):
        """Analyze texture patterns in the image with enhanced detection."""
        # Convert to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Calculate basic texture metrics
        roughness = np.std(gray) / 255.0
        smoothness = 1.0 - roughness
        
        # Enhanced texture analysis using multiple methods
        texture_scores = {
            'roughness': round(roughness, 3),
            'smoothness': round(smoothness, 3)
        }
        
        # Analyze texture patterns based on thresholds
        for texture_type, thresholds in self.texture_patterns.items():
            roughness_thresh = thresholds['roughness_threshold']
            smoothness_thresh = thresholds['smoothness_threshold']
            
            # Calculate texture score based on how well it matches the pattern
            if texture_type == 'smooth':
                score = max(0, (smoothness - smoothness_thresh) / (1 - smoothness_thresh))
            elif texture_type == 'rough':
                score = max(0, (roughness - roughness_thresh) / (1 - roughness_thresh))
            elif texture_type == 'scaly':
                # Scaly texture has high roughness and moderate smoothness
                score = max(0, (roughness - roughness_thresh) / (1 - roughness_thresh)) * 0.7
            elif texture_type == 'crusty':
                # Crusty texture has very high roughness
                score = max(0, (roughness - roughness_thresh) / (1 - roughness_thresh)) * 1.2
            elif texture_type == 'pearly':
                # Pearly texture has low roughness and high smoothness
                score = max(0, (smoothness - smoothness_thresh) / (1 - smoothness_thresh)) * 0.8
            elif texture_type == 'waxy':
                # Waxy texture has very low roughness and high smoothness
                score = max(0, (smoothness - smoothness_thresh) / (1 - smoothness_thresh)) * 1.1
            
            texture_scores[texture_type] = round(score, 3)
        
        return texture_scores
    
    def _analyze_shapes(self, image):
        """Analyze shapes and patterns in the image."""
        # Convert to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Apply threshold to find contours
        _, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        circular_count = 0
        irregular_count = 0
        
        for contour in contours:
            if len(contour) > 5:  # Need at least 5 points for shape analysis
                # Calculate circularity
                area = cv2.contourArea(contour)
                perimeter = cv2.arcLength(contour, True)
                
                if perimeter > 0:
                    circularity = 4 * np.pi * area / (perimeter * perimeter)
                    
                    if circularity > 0.7:  # More circular
                        circular_count += 1
                    elif circularity < 0.3:  # More irregular
                        irregular_count += 1
        
        return {
            'circular_lesions': circular_count,
            'irregular_shapes': irregular_count
        }
    
    def _analyze_text(self, description):
        """Analyze text description for disease indicators."""
        if not description:
            return {'predictions': [], 'confidence': 0.0}
        
        # Convert to lowercase for matching
        text = description.lower()
        
        # Count keyword matches for each disease
        disease_scores = {}
        
        for disease, info in self.diseases.items():
            score = 0
            keywords = info['keywords']
            
            for keyword in keywords:
                if keyword in text:
                    score += 1
            
            # Calculate confidence based on keyword matches
            if score > 0:
                confidence = min(score / len(keywords) * 100, 90)  # Max 90% confidence
                disease_scores[disease] = confidence
        
        # Sort by confidence
        sorted_diseases = sorted(disease_scores.items(), key=lambda x: x[1], reverse=True)
        
        results = {
            'predictions': [],
            'confidence': 0.0,
            'text_analysis': {
                'matched_keywords': {},
                'total_keywords_found': sum(disease_scores.values())
            }
        }
        
        # Add top predictions
        for disease, confidence in sorted_diseases[:3]:
            results['predictions'].append({
                'disease': disease,
                'confidence': round(confidence, 2),
                'source': 'text_analysis'
            })
        
        if results['predictions']:
            results['confidence'] = round(max(p['confidence'] for p in results['predictions']), 2)
        
        return results
    
    def _combine_analysis(self, image_results, text_results):
        """Combine image and text analysis results."""
        combined_predictions = {}
        
        # Combine predictions from both sources
        for result in [image_results, text_results]:
            if 'predictions' in result:
                for pred in result['predictions']:
                    disease = pred['disease']
                    confidence = pred['confidence']
                    source = pred['source']
                    
                    if disease not in combined_predictions:
                        combined_predictions[disease] = {
                            'confidence': 0.0,
                            'sources': [],
                            'total_confidence': 0.0
                        }
                    
                    combined_predictions[disease]['sources'].append(source)
                    combined_predictions[disease]['total_confidence'] += confidence
        
        # Calculate final confidence scores
        final_predictions = []
        for disease, info in combined_predictions.items():
            # Weight image analysis more heavily if both sources available
            if len(info['sources']) > 1:
                final_confidence = min(info['total_confidence'] * 1.2, 95)  # Boost confidence
            else:
                final_confidence = info['total_confidence']
            
            final_predictions.append({
                'disease': disease,
                'confidence': round(final_confidence, 2),
                'sources': info['sources']
            })
        
        # Sort by confidence
        final_predictions.sort(key=lambda x: x['confidence'], reverse=True)
        
        return {
            'predictions': final_predictions[:3],  # Top 3 predictions
            'confidence': round(final_predictions[0]['confidence'] if final_predictions else 0.0, 2),
            'image_analysis': image_results.get('image_analysis', {}),
            'text_analysis': text_results.get('text_analysis', {}),
            'recommendation': self._generate_recommendation(final_predictions)
        }
    
    def _analyze_cancer_indicators(self, image, hsv):
        """Analyze image for specific cancer indicators."""
        cancer_scores = {
            'melanoma': 0.0,
            'basal_cell_carcinoma': 0.0,
            'squamous_cell_carcinoma': 0.0,
            'actinic_keratosis': 0.0
        }
        
        # Analyze color patterns for cancer indicators
        color_analysis = self._analyze_colors(hsv)
        
        # Melanoma indicators
        if color_analysis['brown_melanoma'] > 0.1 or color_analysis['black_melanoma'] > 0.05:
            cancer_scores['melanoma'] = (color_analysis['brown_melanoma'] + color_analysis['black_melanoma']) * 1.5
        
        # Basal cell carcinoma indicators
        if color_analysis['pink_basal'] > 0.15 or color_analysis['pearly_white'] > 0.1:
            cancer_scores['basal_cell_carcinoma'] = (color_analysis['pink_basal'] + color_analysis['pearly_white']) * 1.2
        
        # Squamous cell carcinoma indicators
        if color_analysis['red_inflammation'] > 0.2:
            cancer_scores['squamous_cell_carcinoma'] = color_analysis['red_inflammation'] * 1.0
        
        # Actinic keratosis indicators
        if color_analysis['yellow_scales'] > 0.1:
            cancer_scores['actinic_keratosis'] = color_analysis['yellow_scales'] * 1.1
        
        return cancer_scores
    
    def _analyze_abcde_criteria(self, image):
        """Analyze image using ABCDE criteria for melanoma detection."""
        # Convert to grayscale for analysis
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Apply threshold to find lesions
        _, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        abcde_scores = {
            'asymmetry': 0.0,
            'border_irregularity': 0.0,
            'color_variation': 0.0,
            'diameter_large': 0.0,
            'evolution': 0.0,
            'total_score': 0.0
        }
        
        if contours:
            # Find the largest contour (main lesion)
            largest_contour = max(contours, key=cv2.contourArea)
            
            if len(largest_contour) > 5:
                # A - Asymmetry
                abcde_scores['asymmetry'] = self._calculate_asymmetry(largest_contour)
                
                # B - Border Irregularity
                abcde_scores['border_irregularity'] = self._calculate_border_irregularity(largest_contour)
                
                # C - Color Variation
                abcde_scores['color_variation'] = self._calculate_color_variation(image, largest_contour)
                
                # D - Diameter
                abcde_scores['diameter_large'] = self._calculate_diameter(largest_contour)
                
                # E - Evolution (cannot be determined from single image, but we can estimate based on other factors)
                abcde_scores['evolution'] = (abcde_scores['asymmetry'] + abcde_scores['border_irregularity']) / 2
                
                # Calculate total score
                abcde_scores['total_score'] = sum([
                    abcde_scores['asymmetry'],
                    abcde_scores['border_irregularity'],
                    abcde_scores['color_variation'],
                    abcde_scores['diameter_large'],
                    abcde_scores['evolution']
                ])
        
        return abcde_scores
    
    def _calculate_asymmetry(self, contour):
        """Calculate asymmetry score for a contour."""
        # Fit ellipse to contour
        if len(contour) >= 5:
            ellipse = cv2.fitEllipse(contour)
            center, axes, angle = ellipse
            
            # Calculate asymmetry based on ellipse axes
            major_axis = max(axes)
            minor_axis = min(axes)
            
            if major_axis > 0:
                asymmetry = 1 - (minor_axis / major_axis)
                return min(asymmetry * 2, 1.0)  # Scale to 0-1 range
        
        return 0.0
    
    def _calculate_border_irregularity(self, contour):
        """Calculate border irregularity score."""
        if len(contour) < 5:
            return 0.0
        
        # Calculate perimeter and area
        perimeter = cv2.arcLength(contour, True)
        area = cv2.contourArea(contour)
        
        if area > 0:
            # Circularity measure (perfect circle = 1.0)
            circularity = 4 * np.pi * area / (perimeter * perimeter)
            
            # Irregularity is inverse of circularity
            irregularity = 1 - circularity
            return min(irregularity * 1.5, 1.0)  # Scale to 0-1 range
        
        return 0.0
    
    def _calculate_color_variation(self, image, contour):
        """Calculate color variation within the lesion."""
        # Create mask for the contour
        mask = np.zeros(image.shape[:2], dtype=np.uint8)
        cv2.fillPoly(mask, [contour], 255)
        
        # Calculate color statistics within the lesion
        mean_color = cv2.mean(image, mask=mask)
        std_color = np.std(image, axis=(0, 1))
        
        # Calculate color variation score
        color_variation = np.mean(std_color) / 255.0
        return min(color_variation * 2, 1.0)  # Scale to 0-1 range
    
    def _calculate_diameter(self, contour):
        """Calculate diameter score based on lesion size."""
        # Calculate bounding rectangle
        x, y, w, h = cv2.boundingRect(contour)
        
        # Calculate equivalent diameter (assuming circular lesion)
        area = cv2.contourArea(contour)
        if area > 0:
            diameter = 2 * np.sqrt(area / np.pi)
            
            # Score based on diameter (6mm is threshold)
            if diameter > 6.0:  # 6mm threshold
                return min((diameter - 6.0) / 10.0, 1.0)  # Scale to 0-1 range
        
        return 0.0
    
    def _generate_recommendation(self, predictions):
        """Generate detailed treatment recommendations based on predictions."""
        if not predictions:
            return {
                'action': 'consult_doctor',
                'urgency': 'low',
                'message': 'Unable to determine condition. Please consult a healthcare professional.',
                'reason': 'No clear indicators detected in the analysis.',
                'next_steps': [
                    'Schedule an appointment with a dermatologist',
                    'Monitor for any changes in the affected area',
                    'Take clear photos for future comparison'
                ]
            }
        
        top_prediction = predictions[0]
        disease = top_prediction['disease']
        confidence = top_prediction['confidence']
        detection_reasons = top_prediction.get('detection_reasons', [])
        
        # Get disease information
        disease_info = self.diseases.get(disease, {})
        severity = disease_info.get('severity', 'unknown')
        risk_factors = disease_info.get('risk_factors', [])
        warning_signs = disease_info.get('warning_signs', [])
        is_cancer = top_prediction.get('is_cancer', False)
        
        # Generate detailed recommendation based on confidence and severity
        if confidence > 85:
            if is_cancer or severity in ['severe_cancer', 'pre_cancer']:
                return {
                    'action': 'immediate_doctor',
                    'urgency': 'high',
                    'message': f'High confidence detection of {disease.replace("_", " ").title()}. Medical attention required immediately.',
                    'reason': f'Detected with {confidence}% confidence. This condition requires prompt medical evaluation.',
                    'detection_factors': detection_reasons,
                    'risk_factors': risk_factors,
                    'warning_signs': warning_signs,
                    'next_steps': [
                        'Seek immediate medical attention',
                        'Schedule appointment with dermatologist within 1-2 weeks',
                        'Avoid sun exposure to the affected area',
                        'Document any changes with photos',
                        'Bring this analysis to your doctor'
                    ],
                    'medical_priority': 'High - Requires prompt evaluation'
                }
            elif severity in ['moderate_to_severe', 'severe']:
                return {
                    'action': 'consult_doctor',
                    'urgency': 'high',
                    'message': f'High confidence detection of {disease.replace("_", " ").title()}. Medical consultation recommended.',
                    'reason': f'Detected with {confidence}% confidence. This condition may require medical treatment.',
                    'detection_factors': detection_reasons,
                    'risk_factors': risk_factors,
                    'warning_signs': warning_signs,
                    'next_steps': [
                        'Schedule appointment with dermatologist within 1-2 weeks',
                        'Monitor for worsening symptoms',
                        'Avoid scratching or irritating the area',
                        'Keep the area clean and dry',
                        'Bring this analysis to your doctor'
                    ],
                    'medical_priority': 'Medium-High - Should be evaluated soon'
                }
            else:
                return {
                    'action': 'consult_doctor',
                    'urgency': 'medium',
                    'message': f'Detected {disease.replace("_", " ").title()} with high confidence. Consider medical consultation.',
                    'reason': f'Detected with {confidence}% confidence. While not immediately serious, medical evaluation is recommended.',
                    'detection_factors': detection_reasons,
                    'risk_factors': risk_factors,
                    'warning_signs': warning_signs,
                    'next_steps': [
                        'Schedule appointment with dermatologist within 2-4 weeks',
                        'Monitor for any changes',
                        'Follow general skin care guidelines',
                        'Consider over-the-counter treatments if appropriate',
                        'Bring this analysis to your doctor'
                    ],
                    'medical_priority': 'Medium - Should be evaluated'
                }
        elif confidence > 60:
            if is_cancer or severity in ['severe_cancer', 'pre_cancer']:
                return {
                    'action': 'consult_doctor',
                    'urgency': 'high',
                    'message': f'Possible {disease.replace("_", " ").title()} detected. Medical evaluation recommended.',
                    'reason': f'Detected with {confidence}% confidence. Cancer-related conditions require medical evaluation.',
                    'detection_factors': detection_reasons,
                    'risk_factors': risk_factors,
                    'warning_signs': warning_signs,
                    'next_steps': [
                        'Schedule appointment with dermatologist within 1-2 weeks',
                        'Monitor for any changes in size, color, or texture',
                        'Avoid sun exposure to the affected area',
                        'Document changes with photos',
                        'Bring this analysis to your doctor'
                    ],
                    'medical_priority': 'High - Should be evaluated soon'
                }
            else:
                return {
                    'action': 'consult_doctor',
                    'urgency': 'medium',
                    'message': f'Possible {disease.replace("_", " ").title()} detected. Consider medical consultation.',
                    'reason': f'Detected with {confidence}% confidence. Medical evaluation can provide proper diagnosis and treatment.',
                    'detection_factors': detection_reasons,
                    'risk_factors': risk_factors,
                    'warning_signs': warning_signs,
                    'next_steps': [
                        'Schedule appointment with dermatologist within 2-4 weeks',
                        'Monitor symptoms and any changes',
                        'Try gentle skin care measures',
                        'Avoid known irritants',
                        'Bring this analysis to your doctor'
                    ],
                    'medical_priority': 'Medium - Should be evaluated'
                }
        elif confidence > 40:
            return {
                'action': 'monitor',
                'urgency': 'medium',
                'message': f'Possible {disease.replace("_", " ").title()} detected. Monitor closely and consider medical consultation.',
                'reason': f'Detected with {confidence}% confidence. While uncertain, monitoring is recommended.',
                'detection_factors': detection_reasons,
                'risk_factors': risk_factors,
                'warning_signs': warning_signs,
                'next_steps': [
                    'Monitor the area closely for changes',
                    'Take photos for comparison over time',
                    'Consider consulting a dermatologist if symptoms persist or worsen',
                    'Follow general skin care guidelines',
                    'Seek medical attention if any warning signs appear'
                ],
                'medical_priority': 'Low-Medium - Monitor and evaluate if needed'
            }
        else:
            return {
                'action': 'monitor',
                'urgency': 'low',
                'message': 'Low confidence detection. Monitor symptoms and consult doctor if they worsen.',
                'reason': f'Detected with {confidence}% confidence. This may be a false positive or very mild condition.',
                'detection_factors': detection_reasons,
                'risk_factors': risk_factors,
                'warning_signs': warning_signs,
                'next_steps': [
                    'Monitor the area for any changes',
                    'Take photos for future comparison',
                    'Follow general skin care guidelines',
                    'Consult a doctor if symptoms worsen or persist',
                    'Consider this analysis as preliminary screening only'
                ],
                'medical_priority': 'Low - Monitor and seek care if needed'
            } 