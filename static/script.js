// SKINALYZE - JavaScript
// Handles file uploads, form submissions, and dynamic UI updates

// Loading Screen Functionality
document.addEventListener('DOMContentLoaded', function() {
    const loadingScreen = document.getElementById('loadingScreen');
    const container = document.querySelector('.container');
    
    if (loadingScreen && container) {
        // Add loading class to container
        container.classList.add('loading');
        
        // Hide loading screen after animations complete
        setTimeout(() => {
            loadingScreen.classList.add('fade-out');
            container.classList.remove('loading');
            container.classList.add('loaded');
            
            // Remove loading screen from DOM after fade out
            setTimeout(() => {
                loadingScreen.remove();
            }, 500);
        }, 3000); // Total loading time: 3 seconds
    }
});

document.addEventListener('DOMContentLoaded', function() {
    // Initialize the application
    initializeApp();
});

function initializeApp() {
    // Set up event listeners
    setupFileUpload();
    setupFormSubmissions();
    setupDragAndDrop();
    
    // Add fade-in animation to cards
    addFadeInAnimation();
}

function setupFileUpload() {
    const fileUploadArea = document.getElementById('fileUploadArea');
    const imageFile = document.getElementById('imageFile');
    const previewArea = document.getElementById('previewArea');
    const imagePreview = document.getElementById('imagePreview');
    const removeImage = document.getElementById('removeImage');
    
    // Click to upload
    fileUploadArea.addEventListener('click', () => {
        imageFile.click();
    });
    
    // File selection
    imageFile.addEventListener('change', (e) => {
        const file = e.target.files[0];
        if (file) {
            handleFileSelection(file);
        }
    });
    
    // Remove image
    removeImage.addEventListener('click', () => {
        imageFile.value = '';
        fileUploadArea.style.display = 'block';
        previewArea.style.display = 'none';
        imagePreview.src = '';
    });
}

function setupDragAndDrop() {
    const fileUploadArea = document.getElementById('fileUploadArea');
    
    // Prevent default drag behaviors
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        fileUploadArea.addEventListener(eventName, preventDefaults, false);
        document.body.addEventListener(eventName, preventDefaults, false);
    });
    
    // Highlight drop area when item is dragged over it
    ['dragenter', 'dragover'].forEach(eventName => {
        fileUploadArea.addEventListener(eventName, highlight, false);
    });
    
    ['dragleave', 'drop'].forEach(eventName => {
        fileUploadArea.addEventListener(eventName, unhighlight, false);
    });
    
    // Handle dropped files
    fileUploadArea.addEventListener('drop', handleDrop, false);
    
    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }
    
    function highlight(e) {
        fileUploadArea.classList.add('drag-over');
    }
    
    function unhighlight(e) {
        fileUploadArea.classList.remove('drag-over');
    }
    
    function handleDrop(e) {
        const dt = e.dataTransfer;
        const files = dt.files;
        
        if (files.length > 0) {
            handleFileSelection(files[0]);
        }
    }
}

function handleFileSelection(file) {
    // Validate file type
    const allowedTypes = ['image/jpeg', 'image/jpg', 'image/png', 'image/gif', 'image/bmp'];
    if (!allowedTypes.includes(file.type)) {
        showMessage('Please select a valid image file (JPG, PNG, GIF, BMP)', 'error');
        return;
    }
    
    // Validate file size (16MB max)
    const maxSize = 16 * 1024 * 1024; // 16MB in bytes
    if (file.size > maxSize) {
        showMessage('File size must be less than 16MB', 'error');
        return;
    }
    
    // Display preview
    const reader = new FileReader();
    reader.onload = function(e) {
        const imagePreview = document.getElementById('imagePreview');
        const fileUploadArea = document.getElementById('fileUploadArea');
        const previewArea = document.getElementById('previewArea');
        
        imagePreview.src = e.target.result;
        fileUploadArea.style.display = 'none';
        previewArea.style.display = 'block';
        
        showMessage('Image uploaded successfully!', 'success');
    };
    reader.readAsDataURL(file);
}

function setupFormSubmissions() {
    // Image upload form
    const uploadForm = document.getElementById('uploadForm');
    uploadForm.addEventListener('submit', handleImageUpload);
    
    // Text analysis form
    const textAnalysisForm = document.getElementById('textAnalysisForm');
    textAnalysisForm.addEventListener('submit', handleTextAnalysis);
}

async function handleImageUpload(e) {
    e.preventDefault();
    
    const formData = new FormData(uploadForm);
    const fileInput = document.getElementById('imageFile');
    
    if (!fileInput.files[0]) {
        showMessage('Please select an image to upload', 'error');
        return;
    }
    
    // Show loading state
    showResultsSection();
    showLoading();
    
    try {
        const response = await fetch('/upload', {
            method: 'POST',
            body: formData
        });
        
        const result = await response.json();
        
        if (response.ok) {
            displayResults(result);
        } else {
            showMessage(result.error || 'An error occurred during analysis', 'error');
            hideResultsSection();
        }
    } catch (error) {
        console.error('Upload error:', error);
        showMessage('Network error. Please try again.', 'error');
        hideResultsSection();
    }
}

async function handleTextAnalysis(e) {
    e.preventDefault();
    
    const textDescription = document.getElementById('textDescription').value.trim();
    
    if (!textDescription) {
        showMessage('Please describe your symptoms', 'error');
        return;
    }
    
    // Show loading state
    showResultsSection();
    showLoading();
    
    try {
        const response = await fetch('/analyze_text', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                description: textDescription
            })
        });
        
        const result = await response.json();
        
        if (response.ok) {
            displayResults(result);
        } else {
            showMessage(result.error || 'An error occurred during analysis', 'error');
            hideResultsSection();
        }
    } catch (error) {
        console.error('Text analysis error:', error);
        showMessage('Network error. Please try again.', 'error');
        hideResultsSection();
    }
}

function showResultsSection() {
    const resultsSection = document.getElementById('resultsSection');
    resultsSection.style.display = 'block';
    resultsSection.scrollIntoView({ behavior: 'smooth' });
}

function hideResultsSection() {
    const resultsSection = document.getElementById('resultsSection');
    //resultsSection.style.display = 'none';
}

function showLoading() {
    const loadingResults = document.getElementById('loadingResults');
    const resultsContent = document.getElementById('resultsContent');
    
    loadingResults.style.display = 'block';
    //resultsContent.style.display = 'none';
}

function hideLoading() {
    const loadingResults = document.getElementById('loadingResults');
    const resultsContent = document.getElementById('resultsContent');
    
    loadingResults.style.display = 'none';
    resultsContent.style.display = 'block';
}

function displayResults(result) {
    hideLoading();
    
    const resultsContent = document.getElementById('resultsContent');
    
    // Debug: Log the result to console
    console.log('AI Analysis Result:', result);
    
    // Handle case where result might be null or undefined
    if (!result) {
        resultsContent.innerHTML = `
            <div class="message error">
                <i class="fas fa-exclamation-triangle"></i>
                <span>Analysis failed. Please try again with a different image.</span>
            </div>
        `;
        return;
    }
    
    if (!result.predictions || result.predictions.length === 0) {
        resultsContent.innerHTML = `
            <div class="message info">
                <i class="fas fa-info-circle"></i>
                <span>No specific conditions detected. Please consult a healthcare professional for proper diagnosis.</span>
            </div>
        `;
        return;
    }
    
    let html = '<div class="fade-in">';
    
    // Display predictions
    html += '<h3><i class="fas fa-list"></i> AI Predictions</h3>';
    
    result.predictions.forEach((prediction, index) => {
        const confidenceClass = getConfidenceClass(prediction.confidence);
        const sources = prediction.sources ? prediction.sources.join(', ') : 'AI analysis';
        const isCancer = prediction.is_cancer || false;
        
        html += `
            <div class="prediction-item ${isCancer ? 'cancer-detection' : ''}">
                <div class="prediction-header">
                    <span class="disease-name">
                        ${capitalizeFirst(prediction.disease)}
                        ${isCancer ? ' <i class="fas fa-exclamation-triangle cancer-icon"></i>' : ''}
                    </span>
                    <span class="confidence ${confidenceClass}">${prediction.confidence}%</span>
                </div>
                <p><strong>Analysis Source:</strong> ${sources}</p>
                
                ${prediction.detection_reasons && prediction.detection_reasons.length > 0 ? `
                    <div class="detection-reasons">
                        <h6><i class="fas fa-search"></i> Detection Reasons:</h6>
                        <ul>
                            ${prediction.detection_reasons.map(reason => `<li>${reason}</li>`).join('')}
                        </ul>
                    </div>
                ` : ''}
            </div>
        `;
    });
    
    // Display detailed recommendation
    if (result.recommendation) {
        const urgencyClass = getUrgencyClass(result.recommendation.urgency);
        const urgencyIcon = getUrgencyIcon(result.recommendation.urgency);
        
        html += `
            <div class="recommendation ${urgencyClass}">
                <h4>
                    <i class="${urgencyIcon}"></i>
                    ${result.recommendation.action.replace('_', ' ').toUpperCase()}
                </h4>
                <p class="recommendation-message">${result.recommendation.message}</p>
                
                ${result.recommendation.reason ? `
                    <div class="recommendation-reason">
                        <h5><i class="fas fa-lightbulb"></i> Why This Recommendation?</h5>
                        <p>${result.recommendation.reason}</p>
                    </div>
                ` : ''}
                
                ${result.recommendation.detection_factors && result.recommendation.detection_factors.length > 0 ? `
                    <div class="detection-factors">
                        <h5><i class="fas fa-search"></i> Detection Factors</h5>
                        <ul>
                            ${result.recommendation.detection_factors.map(factor => `<li>${factor}</li>`).join('')}
                        </ul>
                    </div>
                ` : ''}
                
                ${result.recommendation.risk_factors && result.recommendation.risk_factors.length > 0 ? `
                    <div class="risk-factors">
                        <h5><i class="fas fa-exclamation-triangle"></i> Risk Factors</h5>
                        <ul>
                            ${result.recommendation.risk_factors.map(factor => `<li>${factor}</li>`).join('')}
                        </ul>
                    </div>
                ` : ''}
                
                ${result.recommendation.warning_signs && result.recommendation.warning_signs.length > 0 ? `
                    <div class="warning-signs">
                        <h5><i class="fas fa-bell"></i> Warning Signs to Watch For</h5>
                        <ul>
                            ${result.recommendation.warning_signs.map(sign => `<li>${sign}</li>`).join('')}
                        </ul>
                    </div>
                ` : ''}
                
                ${result.recommendation.next_steps && result.recommendation.next_steps.length > 0 ? `
                    <div class="next-steps">
                        <h5><i class="fas fa-arrow-right"></i> Next Steps</h5>
                        <ol>
                            ${result.recommendation.next_steps.map(step => `<li>${step}</li>`).join('')}
                        </ol>
                    </div>
                ` : ''}
                
                ${result.recommendation.medical_priority ? `
                    <div class="medical-priority">
                        <h5><i class="fas fa-stethoscope"></i> Medical Priority</h5>
                        <p class="priority-level">${result.recommendation.medical_priority}</p>
                    </div>
                ` : ''}
            </div>
        `;
    }
    
    // Display analysis details if available
    if (result.image_analysis || result.text_analysis) {
        html += '<div class="analysis-details">';
        html += '<h4><i class="fas fa-chart-bar"></i> Analysis Details</h4>';
        html += '<div class="detail-grid">';
        
        if (result.image_analysis) {
            if (result.image_analysis.colors) {
                html += '<div class="detail-item">';
                html += '<div class="detail-label">Color Analysis</div>';
                html += '<div class="detail-value">';
                Object.entries(result.image_analysis.colors).forEach(([color, value]) => {
                    html += `${color.replace('_', ' ')}: ${(value * 100).toFixed(1)}%<br>`;
                });
                html += '</div></div>';
            }
            
            if (result.image_analysis.texture) {
                html += '<div class="detail-item">';
                html += '<div class="detail-label">Texture Analysis</div>';
                html += '<div class="detail-value">';
                html += `Roughness: ${(result.image_analysis.texture.roughness * 100).toFixed(1)}%<br>`;
                html += `Smoothness: ${(result.image_analysis.texture.smoothness * 100).toFixed(1)}%`;
                html += '</div></div>';
            }
        }
        
        if (result.text_analysis && result.text_analysis.total_keywords_found) {
            html += '<div class="detail-item">';
            html += '<div class="detail-label">Text Analysis</div>';
            html += '<div class="detail-value">';
            html += `Keywords matched: ${result.text_analysis.total_keywords_found}`;
            html += '</div></div>';
        }
        
        html += '</div></div>';
    }
    
    html += '</div>';
    
    resultsContent.innerHTML = html;
}

function getConfidenceClass(confidence) {
    if (confidence >= 70) return 'high';
    if (confidence >= 40) return 'medium';
    return 'low';
}

function getUrgencyClass(urgency) {
    switch (urgency) {
        case 'high': return 'high-urgency';
        case 'medium': return 'medium-urgency';
        case 'low': return 'low-urgency';
        default: return '';
    }
}

function getUrgencyIcon(urgency) {
    switch (urgency) {
        case 'high': return 'fas fa-exclamation-triangle';
        case 'medium': return 'fas fa-exclamation-circle';
        case 'low': return 'fas fa-info-circle';
        default: return 'fas fa-info-circle';
    }
}

function capitalizeFirst(str) {
    if (str === 'normal_skin') {
        return 'Normal Skin';
    }
    return str.charAt(0).toUpperCase() + str.slice(1).replace('_', ' ');
}

function showMessage(message, type = 'info') {
    // Remove existing messages
    const existingMessages = document.querySelectorAll('.message');
    existingMessages.forEach(msg => msg.remove());
    
    // Create new message
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${type}`;
    messageDiv.innerHTML = `
        <i class="fas fa-${type === 'success' ? 'check-circle' : type === 'error' ? 'times-circle' : 'info-circle'}"></i>
        <span>${message}</span>
    `;
    
    // Insert at the top of the main content
    const mainContent = document.querySelector('.main-content');
    mainContent.insertBefore(messageDiv, mainContent.firstChild);
    
    // Auto-remove after 5 seconds
    setTimeout(() => {
        if (messageDiv.parentNode) {
            messageDiv.remove();
        }
    }, 5000);
}

function addFadeInAnimation() {
    const cards = document.querySelectorAll('.upload-card, .text-analysis-card, .results-card, .disclaimer-card');
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in');
            }
        });
    }, {
        threshold: 0.1
    });
    
    cards.forEach(card => {
        observer.observe(card);
    });
}

// Utility function to format file size
function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
}

// Add some CSS for drag-over state
const style = document.createElement('style');
style.textContent = `
    .file-upload-area.drag-over {
        border-color: #3498db;
        background: rgba(52, 152, 219, 0.15);
        transform: scale(1.02);
    }
    
    .file-upload-area.drag-over i {
        color: #2980b9;
    }
`;
document.head.appendChild(style); 