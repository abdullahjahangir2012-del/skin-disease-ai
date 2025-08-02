#!/usr/bin/env python3
"""
Skin Disease Detection AI - Skin Database
Contains comprehensive information about skin diseases, symptoms, and treatments.
"""

class SkinDatabase:
    """Database of skin diseases with detailed information."""
    
    def __init__(self):
        """Initialize the skin disease database."""
        self.diseases = {
            'acne': {
                'name': 'Acne',
                'description': 'A common skin condition that occurs when hair follicles become plugged with oil and dead skin cells.',
                'symptoms': [
                    'Whiteheads (closed plugged pores)',
                    'Blackheads (open plugged pores)',
                    'Small red, tender bumps (papules)',
                    'Pimples (pustules)',
                    'Large, painful lumps under the skin (nodules)',
                    'Painful, pus-filled lumps under the skin (cystic lesions)'
                ],
                'causes': [
                    'Excess oil production',
                    'Hair follicles clogged by oil and dead skin cells',
                    'Bacteria',
                    'Excess activity of a type of hormone (androgens)'
                ],
                'treatments': [
                    'Over-the-counter treatments with benzoyl peroxide or salicylic acid',
                    'Prescription medications (retinoids, antibiotics)',
                    'Lifestyle changes (gentle cleansing, avoiding touching face)',
                    'Professional treatments (chemical peels, laser therapy)'
                ],
                'prevention': [
                    'Wash face twice daily with gentle cleanser',
                    'Avoid touching face frequently',
                    'Use non-comedogenic products',
                    'Manage stress levels',
                    'Maintain healthy diet'
                ],
                'severity_levels': {
                    'mild': 'Few pimples, mostly whiteheads and blackheads',
                    'moderate': 'More pimples, some inflammation',
                    'severe': 'Many inflamed pimples, nodules, and cysts'
                },
                'when_to_see_doctor': 'If acne is severe, painful, or not responding to over-the-counter treatments',
                'risk_factors': ['Hormonal changes', 'Family history', 'Certain medications', 'Diet']
            },
            
            'eczema': {
                'name': 'Eczema (Atopic Dermatitis)',
                'description': 'A condition that makes your skin red and itchy. It\'s common in children but can occur at any age.',
                'symptoms': [
                    'Dry, sensitive skin',
                    'Intense itching',
                    'Red patches on skin',
                    'Rough, scaly patches',
                    'Oozing or crusting',
                    'Thickened skin'
                ],
                'causes': [
                    'Genetic factors',
                    'Environmental triggers',
                    'Immune system dysfunction',
                    'Skin barrier defects'
                ],
                'treatments': [
                    'Moisturizing regularly',
                    'Topical corticosteroids',
                    'Antihistamines for itching',
                    'Avoiding triggers',
                    'Wet wrap therapy'
                ],
                'prevention': [
                    'Moisturize skin regularly',
                    'Identify and avoid triggers',
                    'Use gentle soaps and detergents',
                    'Take shorter, cooler showers',
                    'Wear cotton clothing'
                ],
                'severity_levels': {
                    'mild': 'Occasional patches, mild itching',
                    'moderate': 'More frequent flare-ups, moderate itching',
                    'severe': 'Widespread patches, intense itching, sleep disruption'
                },
                'when_to_see_doctor': 'If eczema is severe, infected, or not responding to treatment',
                'risk_factors': ['Family history', 'Allergies', 'Asthma', 'Environmental factors']
            },
            
            'psoriasis': {
                'name': 'Psoriasis',
                'description': 'A skin disorder that causes skin cells to multiply up to 10 times faster than normal, creating thick, red patches.',
                'symptoms': [
                    'Red patches of skin covered with thick, silvery scales',
                    'Small scaling spots',
                    'Dry, cracked skin that may bleed',
                    'Itching, burning, or soreness',
                    'Thickened, pitted, or ridged nails',
                    'Swollen and stiff joints'
                ],
                'causes': [
                    'Immune system problems',
                    'Genetic factors',
                    'Environmental triggers',
                    'Stress and infections'
                ],
                'treatments': [
                    'Topical treatments (corticosteroids, vitamin D analogues)',
                    'Light therapy (phototherapy)',
                    'Systemic medications',
                    'Biologic drugs',
                    'Lifestyle modifications'
                ],
                'prevention': [
                    'Keep skin moisturized',
                    'Avoid triggers (stress, infections, injuries)',
                    'Get moderate sun exposure',
                    'Maintain healthy lifestyle',
                    'Avoid smoking and excessive alcohol'
                ],
                'severity_levels': {
                    'mild': 'Less than 3% of body affected',
                    'moderate': '3-10% of body affected',
                    'severe': 'More than 10% of body affected'
                },
                'when_to_see_doctor': 'If psoriasis is severe, painful, or affecting quality of life',
                'risk_factors': ['Family history', 'Stress', 'Infections', 'Obesity', 'Smoking']
            },
            
            'dermatitis': {
                'name': 'Dermatitis',
                'description': 'A general term for skin inflammation. There are several types including contact dermatitis and seborrheic dermatitis.',
                'symptoms': [
                    'Red rash',
                    'Itching',
                    'Dry, cracked skin',
                    'Blisters or oozing',
                    'Thickened skin',
                    'Burning sensation'
                ],
                'causes': [
                    'Contact with irritants or allergens',
                    'Genetic factors',
                    'Environmental factors',
                    'Stress and hormonal changes'
                ],
                'treatments': [
                    'Avoiding triggers',
                    'Topical corticosteroids',
                    'Antihistamines',
                    'Moisturizers',
                    'Cool compresses'
                ],
                'prevention': [
                    'Identify and avoid triggers',
                    'Use protective clothing',
                    'Moisturize regularly',
                    'Use gentle skin care products',
                    'Manage stress'
                ],
                'severity_levels': {
                    'mild': 'Slight redness and itching',
                    'moderate': 'More pronounced rash and discomfort',
                    'severe': 'Widespread rash, blisters, intense itching'
                },
                'when_to_see_doctor': 'If dermatitis is severe, infected, or not improving with treatment',
                'risk_factors': ['Allergies', 'Occupational exposure', 'Family history', 'Stress']
            },
            
            'melanoma': {
                'name': 'Melanoma',
                'description': 'A serious form of skin cancer that begins in cells known as melanocytes. Early detection is crucial.',
                'symptoms': [
                    'New mole or growth on skin',
                    'Existing mole that changes in size, shape, or color',
                    'Mole with irregular borders',
                    'Mole with multiple colors',
                    'Mole larger than 6mm',
                    'Mole that itches, bleeds, or becomes painful'
                ],
                'causes': [
                    'Excessive UV radiation exposure',
                    'Genetic factors',
                    'Fair skin, light hair, and light eyes',
                    'History of severe sunburns',
                    'Family history of melanoma'
                ],
                'treatments': [
                    'Surgical removal',
                    'Immunotherapy',
                    'Targeted therapy',
                    'Chemotherapy',
                    'Radiation therapy'
                ],
                'prevention': [
                    'Use broad-spectrum sunscreen (SPF 30+)',
                    'Seek shade during peak sun hours',
                    'Wear protective clothing',
                    'Avoid tanning beds',
                    'Regular skin self-exams'
                ],
                'severity_levels': {
                    'stage_0': 'Melanoma in situ (very early)',
                    'stage_1': 'Localized, thin melanoma',
                    'stage_2': 'Localized, thicker melanoma',
                    'stage_3': 'Spread to nearby lymph nodes',
                    'stage_4': 'Spread to distant organs'
                },
                'when_to_see_doctor': 'Immediately if you notice any suspicious moles or skin changes',
                'risk_factors': ['Fair skin', 'Excessive sun exposure', 'Family history', 'Many moles', 'Weakened immune system']
            },
            
            'rosacea': {
                'name': 'Rosacea',
                'description': 'A chronic skin condition that causes redness and visible blood vessels in your face, often with small, red, pus-filled bumps.',
                'symptoms': [
                    'Facial redness',
                    'Visible blood vessels',
                    'Swollen, red bumps',
                    'Eye problems (ocular rosacea)',
                    'Enlarged nose (rhinophyma)',
                    'Burning or stinging sensation'
                ],
                'causes': [
                    'Genetic factors',
                    'Environmental triggers',
                    'Immune system response',
                    'Blood vessel abnormalities',
                    'Microscopic skin mites'
                ],
                'treatments': [
                    'Topical medications (metronidazole, azelaic acid)',
                    'Oral antibiotics',
                    'Laser therapy',
                    'Lifestyle modifications',
                    'Avoiding triggers'
                ],
                'prevention': [
                    'Identify and avoid triggers',
                    'Use gentle skin care',
                    'Protect skin from sun',
                    'Manage stress',
                    'Avoid extreme temperatures'
                ],
                'severity_levels': {
                    'mild': 'Occasional flushing and redness',
                    'moderate': 'Persistent redness and visible blood vessels',
                    'severe': 'Bumps, pimples, and thickened skin'
                },
                'when_to_see_doctor': 'If rosacea is affecting quality of life or causing eye problems',
                'risk_factors': ['Fair skin', 'Family history', 'Age 30-50', 'Female gender', 'Sun exposure']
            },
            
            'vitiligo': {
                'name': 'Vitiligo',
                'description': 'A condition in which the skin loses its pigment cells (melanocytes), resulting in discolored patches.',
                'symptoms': [
                    'White patches on skin',
                    'Premature whitening of hair',
                    'Loss of color in mucous membranes',
                    'Loss of color in retina',
                    'Itching in affected areas'
                ],
                'causes': [
                    'Autoimmune disorder',
                    'Genetic factors',
                    'Environmental triggers',
                    'Stress or trauma to skin',
                    'Chemical exposure'
                ],
                'treatments': [
                    'Topical corticosteroids',
                    'Light therapy (phototherapy)',
                    'Depigmentation therapy',
                    'Surgical treatments',
                    'Cosmetic camouflage'
                ],
                'prevention': [
                    'Protect skin from sun',
                    'Avoid skin trauma',
                    'Manage stress',
                    'Use sunscreen',
                    'Avoid chemical exposure'
                ],
                'severity_levels': {
                    'mild': 'Few small patches',
                    'moderate': 'Multiple patches on different areas',
                    'severe': 'Widespread depigmentation'
                },
                'when_to_see_doctor': 'If vitiligo is spreading rapidly or causing emotional distress',
                'risk_factors': ['Family history', 'Autoimmune disorders', 'Stress', 'Chemical exposure']
            },
            
            'hives': {
                'name': 'Hives (Urticaria)',
                'description': 'A skin reaction that causes red, itchy welts on the surface of the skin, often triggered by an allergic reaction.',
                'symptoms': [
                    'Red or skin-colored welts',
                    'Itching',
                    'Swelling',
                    'Welts that change shape and location',
                    'Burning or stinging sensation',
                    'Angioedema (swelling under skin)'
                ],
                'causes': [
                    'Allergic reactions',
                    'Medications',
                    'Food allergies',
                    'Insect stings',
                    'Infections',
                    'Stress',
                    'Physical triggers (heat, cold, pressure)'
                ],
                'treatments': [
                    'Antihistamines',
                    'Corticosteroids',
                    'Avoiding triggers',
                    'Cool compresses',
                    'Anti-itch creams'
                ],
                'prevention': [
                    'Identify and avoid triggers',
                    'Keep food diary',
                    'Use hypoallergenic products',
                    'Manage stress',
                    'Avoid extreme temperatures'
                ],
                'severity_levels': {
                    'mild': 'Few welts, mild itching',
                    'moderate': 'Multiple welts, moderate discomfort',
                    'severe': 'Widespread welts, intense itching, difficulty breathing'
                },
                'when_to_see_doctor': 'If hives are severe, accompanied by difficulty breathing, or last more than 6 weeks',
                'risk_factors': ['Allergies', 'Autoimmune disorders', 'Infections', 'Stress', 'Certain medications']
            }
        }
    
    def get_all_diseases(self):
        """Get information about all diseases."""
        return self.diseases
    
    def get_disease_info(self, disease_name):
        """Get detailed information about a specific disease."""
        return self.diseases.get(disease_name.lower(), None)
    
    def search_diseases(self, keyword):
        """Search diseases by keyword in name, symptoms, or description."""
        results = []
        keyword_lower = keyword.lower()
        
        for disease_name, disease_info in self.diseases.items():
            # Search in name
            if keyword_lower in disease_info['name'].lower():
                results.append(disease_name)
                continue
            
            # Search in description
            if keyword_lower in disease_info['description'].lower():
                results.append(disease_name)
                continue
            
            # Search in symptoms
            for symptom in disease_info['symptoms']:
                if keyword_lower in symptom.lower():
                    results.append(disease_name)
                    break
        
        return list(set(results))  # Remove duplicates
    
    def get_diseases_by_severity(self, severity):
        """Get diseases filtered by severity level."""
        results = []
        
        for disease_name, disease_info in self.diseases.items():
            if severity in disease_info['severity_levels']:
                results.append(disease_name)
        
        return results
    
    def get_common_symptoms(self):
        """Get a list of common symptoms across all diseases."""
        all_symptoms = set()
        
        for disease_info in self.diseases.values():
            all_symptoms.update(disease_info['symptoms'])
        
        return sorted(list(all_symptoms))
    
    def get_treatment_options(self, disease_name):
        """Get treatment options for a specific disease."""
        disease_info = self.get_disease_info(disease_name)
        if disease_info:
            return disease_info['treatments']
        return []
    
    def get_prevention_tips(self, disease_name):
        """Get prevention tips for a specific disease."""
        disease_info = self.get_disease_info(disease_name)
        if disease_info:
            return disease_info['prevention']
        return []
    
    def get_emergency_conditions(self):
        """Get list of conditions that require immediate medical attention."""
        emergency_conditions = []
        
        for disease_name, disease_info in self.diseases.items():
            if 'immediate' in disease_info.get('when_to_see_doctor', '').lower():
                emergency_conditions.append(disease_name)
        
        return emergency_conditions 