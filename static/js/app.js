// DOM elements
const textInput = document.getElementById('textInput');
const analyzeBtn = document.getElementById('analyzeBtn');
const resultSection = document.getElementById('resultSection');
const resultContent = document.getElementById('resultContent');
const loadingSection = document.getElementById('loadingSection');
const closeResult = document.getElementById('closeResult');
const charCount = document.querySelector('.char-count');

// API endpoint
const API_BASE_URL = window.location.origin;
const PREDICT_ENDPOINT = `${API_BASE_URL}/api/predict`;

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    setupEventListeners();
    updateCharCount();
});

// Setup event listeners
function setupEventListeners() {
    // Text input events
    textInput.addEventListener('input', updateCharCount);
    textInput.addEventListener('keydown', handleKeyDown);
    
    // Button events
    analyzeBtn.addEventListener('click', analyzeText);
    closeResult.addEventListener('click', hideResult);
    
    // Auto-resize textarea
    textInput.addEventListener('input', autoResize);
}

// Update character count
function updateCharCount() {
    const count = textInput.value.length;
    charCount.textContent = `${count} character${count !== 1 ? 's' : ''}`;
    
    // Enable/disable analyze button based on input
    analyzeBtn.disabled = count === 0;
}

// Handle Enter key (Ctrl+Enter to submit)
function handleKeyDown(event) {
    if (event.ctrlKey && event.key === 'Enter') {
        event.preventDefault();
        analyzeText();
    }
}

// Auto-resize textarea
function autoResize() {
    textInput.style.height = 'auto';
    textInput.style.height = textInput.scrollHeight + 'px';
}

// Analyze text function
async function analyzeText() {
    const text = textInput.value.trim();
    
    if (!text) {
        showError('Please enter some text to analyze.');
        return;
    }
    
    // Show loading state
    showLoading();
    hideResult();
    
    try {
        const response = await fetch(PREDICT_ENDPOINT, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text: text })
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.message || 'An error occurred during analysis.');
        }
        
        // Display results
        displayResults(data);
        
    } catch (error) {
        console.error('Error:', error);
        showError(error.message || 'Failed to analyze text. Please try again.');
    } finally {
        hideLoading();
    }
}

// Display results
function displayResults(data) {
    const isHate = data.is_hate_speech;
    const prediction = data.prediction;
    const confidence = data.confidence;
    
    const resultHTML = `
        <div class="result-item">
            <div class="result-icon ${isHate ? 'hate' : 'safe'}">
                <i class="fas ${isHate ? 'fa-exclamation-triangle' : 'fa-check-circle'}"></i>
            </div>
            <div class="result-text">
                <div class="result-label">Classification</div>
                <div class="result-value">${prediction}</div>
            </div>
            <span class="confidence-badge ${confidence.toLowerCase()}">${confidence} Confidence</span>
        </div>
        
        <div class="result-item">
            <div class="result-icon">
                <i class="fas fa-info-circle" style="background: #bee3f8; color: #3182ce;"></i>
            </div>
            <div class="result-text">
                <div class="result-label">Analysis Details</div>
                <div class="result-value">
                    ${isHate 
                        ? 'This text has been classified as containing hate speech or abusive content. Please review and consider the impact of such language.'
                        : 'This text appears to be free of hate speech and abusive content.'
                    }
                </div>
            </div>
        </div>
        
        <div class="result-item">
            <div class="result-icon">
                <i class="fas fa-clock" style="background: #fef5e7; color: #d69e2e;"></i>
            </div>
            <div class="result-text">
                <div class="result-label">Analyzed Text</div>
                <div class="result-value" style="font-style: italic; max-width: 100%; word-wrap: break-word;">
                    "${data.text}"
                </div>
            </div>
        </div>
    `;
    
    resultContent.innerHTML = resultHTML;
    showResult();
    
    // Add success animation
    resultSection.style.animation = 'none';
    resultSection.offsetHeight; // Trigger reflow
    resultSection.style.animation = 'slideIn 0.5s ease';
}

// Show loading state
function showLoading() {
    loadingSection.classList.remove('hidden');
    analyzeBtn.disabled = true;
    analyzeBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Analyzing...';
}

// Hide loading state
function hideLoading() {
    loadingSection.classList.add('hidden');
    analyzeBtn.disabled = false;
    analyzeBtn.innerHTML = '<i class="fas fa-search"></i> Analyze Text';
}

// Show result section
function showResult() {
    resultSection.classList.remove('hidden');
    resultSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// Hide result section
function hideResult() {
    resultSection.classList.add('hidden');
}

// Show error message
function showError(message) {
    const errorHTML = `
        <div class="result-item">
            <div class="result-icon" style="background: #fed7d7; color: #c53030;">
                <i class="fas fa-exclamation-circle"></i>
            </div>
            <div class="result-text">
                <div class="result-label">Error</div>
                <div class="result-value">${message}</div>
            </div>
        </div>
    `;
    
    resultContent.innerHTML = errorHTML;
    showResult();
}

// Add some helpful tips
function addTips() {
    const tips = [
        'Try analyzing different types of text to see how the model performs.',
        'The model is trained to detect hate speech and abusive content.',
        'Use Ctrl+Enter to quickly analyze text.',
        'Results are based on AI analysis and should be reviewed by humans.'
    ];
    
    // You can add a tips section to the UI if needed
    console.log('Tips:', tips);
}

// Initialize tips
addTips();

// Add some keyboard shortcuts
document.addEventListener('keydown', function(event) {
    // Escape key to close results
    if (event.key === 'Escape' && !resultSection.classList.contains('hidden')) {
        hideResult();
    }
    
    // Focus on text input when pressing '/' key
    if (event.key === '/' && event.target !== textInput) {
        event.preventDefault();
        textInput.focus();
    }
});

// Add some visual feedback for better UX
analyzeBtn.addEventListener('mouseenter', function() {
    if (!this.disabled) {
        this.style.transform = 'translateY(-2px)';
    }
});

analyzeBtn.addEventListener('mouseleave', function() {
    this.style.transform = 'translateY(0)';
});

// Add some helpful placeholder text rotation
const placeholders = [
    'Type or paste your text here...',
    'Example: "This is a test message"',
    'Try different types of content...',
    'The AI will analyze your text for hate speech...'
];

let placeholderIndex = 0;
setInterval(() => {
    placeholderIndex = (placeholderIndex + 1) % placeholders.length;
    if (textInput.value === '') {
        textInput.placeholder = placeholders[placeholderIndex];
    }
}, 5000); 