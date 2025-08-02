#!/usr/bin/env python3
"""
Populate treatments database with initial data
"""

import sqlite3

def populate_treatments():
    """Populate the treatments table with initial data."""
    
    treatments_data = [
        {
            'disease_name': 'melanoma',
            'home_remedies': 'None - Immediate medical attention required',
            'otc_medications': 'None - Prescription treatment only',
            'specialist_recommendation': 'URGENT: Consult dermatologist immediately for biopsy and treatment',
            'risk_level': 'high'
        },
        {
            'disease_name': 'basal_cell_carcinoma',
            'home_remedies': 'Protect from sun exposure, avoid picking or scratching',
            'otc_medications': 'None - Requires medical treatment',
            'specialist_recommendation': 'Schedule appointment with dermatologist for surgical removal',
            'risk_level': 'medium'
        },
        {
            'disease_name': 'squamous_cell_carcinoma',
            'home_remedies': 'Protect from sun exposure, avoid irritation',
            'otc_medications': 'None - Requires medical treatment',
            'specialist_recommendation': 'Consult dermatologist for treatment options',
            'risk_level': 'medium'
        },
        {
            'disease_name': 'acne',
            'home_remedies': 'Gentle cleansing twice daily, avoid touching face, use non-comedogenic products',
            'otc_medications': 'Benzoyl peroxide 2.5-5%, Salicylic acid 0.5-2%, Tea tree oil',
            'specialist_recommendation': 'See dermatologist if severe, persistent, or scarring',
            'risk_level': 'low'
        },
        {
            'disease_name': 'eczema',
            'home_remedies': 'Moisturize frequently, avoid hot showers, use gentle cleansers, identify triggers',
            'otc_medications': 'Hydrocortisone 1% cream, Ceramide moisturizers, Colloidal oatmeal',
            'specialist_recommendation': 'Consult dermatologist for prescription treatments if severe',
            'risk_level': 'low'
        },
        {
            'disease_name': 'psoriasis',
            'home_remedies': 'Moisturize regularly, get moderate sun exposure, avoid stress triggers',
            'otc_medications': 'Coal tar products, Salicylic acid, Moisturizers with urea',
            'specialist_recommendation': 'See dermatologist for prescription treatments and monitoring',
            'risk_level': 'medium'
        },
        {
            'disease_name': 'rosacea',
            'home_remedies': 'Avoid triggers (spicy foods, alcohol, extreme temperatures), gentle skincare',
            'otc_medications': 'Metronidazole gel, Azelaic acid, Green-tinted makeup',
            'specialist_recommendation': 'Consult dermatologist for prescription treatments',
            'risk_level': 'low'
        },
        {
            'disease_name': 'fungal_infection',
            'home_remedies': 'Keep area dry, change socks frequently, avoid sharing personal items',
            'otc_medications': 'Clotrimazole, Miconazole, Terbinafine cream',
            'specialist_recommendation': 'See doctor if infection persists or spreads',
            'risk_level': 'low'
        },
        {
            'disease_name': 'hives',
            'home_remedies': 'Cool compresses, avoid scratching, identify and avoid triggers',
            'otc_medications': 'Antihistamines (Benadryl, Claritin), Calamine lotion',
            'specialist_recommendation': 'Seek immediate care if accompanied by difficulty breathing',
            'risk_level': 'medium'
        },
        {
            'disease_name': 'contact_dermatitis',
            'home_remedies': 'Avoid irritant/allergen, cool compresses, gentle cleansing',
            'otc_medications': 'Hydrocortisone 1% cream, Calamine lotion, Antihistamines',
            'specialist_recommendation': 'See dermatologist for patch testing if recurrent',
            'risk_level': 'low'
        },
        {
            'disease_name': 'vitiligo',
            'home_remedies': 'Protect from sun exposure, use sunscreen, camouflage makeup',
            'otc_medications': 'None effective - requires medical treatment',
            'specialist_recommendation': 'Consult dermatologist for treatment options',
            'risk_level': 'low'
        },
        {
            'disease_name': 'actinic_keratosis',
            'home_remedies': 'Protect from sun exposure, use broad-spectrum sunscreen',
            'otc_medications': 'None - requires medical treatment',
            'specialist_recommendation': 'See dermatologist for removal and monitoring',
            'risk_level': 'medium'
        }
    ]
    
    conn = sqlite3.connect('skin_ai.db')
    cursor = conn.cursor()
    
    # Clear existing data
    cursor.execute('DELETE FROM treatments')
    
    # Insert new data
    for treatment in treatments_data:
        cursor.execute('''
            INSERT INTO treatments (disease_name, home_remedies, otc_medications, specialist_recommendation, risk_level)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            treatment['disease_name'],
            treatment['home_remedies'],
            treatment['otc_medications'],
            treatment['specialist_recommendation'],
            treatment['risk_level']
        ))
    
    conn.commit()
    conn.close()
    
    print(f"✅ Populated {len(treatments_data)} treatment records")

if __name__ == '__main__':
    populate_treatments() 