/**
 * Quiz State Machine
 * Manages quiz flow and state transitions in a clean, testable way
 */

class QuizStateMachine {
    constructor() {
        this.currentState = 'q1';
        this.responses = {};
        this.stateConfig = {
            'q1': {
                element: 'q1',
                next: this.handleQ1Next.bind(this),
                collect: this.collectQ1Data.bind(this),
                step: 1
            },
            'q2': {
                element: 'q2',
                next: this.handleQ2Next.bind(this),
                collect: this.collectQ2Data.bind(this),
                step: 2
            },
            'q2b': {
                element: 'q2b',
                next: this.handleQ2bNext.bind(this),
                collect: this.collectQ2bData.bind(this),
                step: 2.5
            },
            'q3': {
                element: 'q3',
                next: this.handleQ3Next.bind(this),
                collect: this.collectQ3Data.bind(this),
                step: 3
            },
            'q4': {
                element: 'q4',
                next: this.handleQ4Next.bind(this),
                collect: this.collectQ4Data.bind(this),
                step: 4
            },
            'q5': {
                element: 'q5',
                next: this.handleQ5Next.bind(this),
                collect: this.collectQ5Data.bind(this),
                step: 5
            },
            'q5b': {
                element: 'q5b',
                next: this.handleQ5bNext.bind(this),
                collect: this.collectQ5bData.bind(this),
                step: 5.5
            },
            'q6': {
                element: 'q6',
                next: this.handleQ6Next.bind(this),
                collect: this.collectQ6Data.bind(this),
                step: 6
            },
            'results': {
                element: 'results',
                next: null,
                collect: null,
                step: 7
            }
        };
    }

    // State transition handlers
    handleQ1Next() {
        return 'q2';
    }

    handleQ2Next() {
        if (this.responses.knows_universities) {
            return 'q2b';
        }
        return 'q3';
    }

    handleQ2bNext() {
        return 'q3';
    }

    handleQ3Next() {
        return 'q4';
    }

    handleQ4Next() {
        return 'q5';
    }

    handleQ5Next() {
        // If user selects "home", skip city question and go to Q6
        const locationPreference = this.responses.test_location_preference;
        if (locationPreference === 'home') {
            return 'q6';
        }
        // For "center" or "either", ask for city
        return 'q5b';
    }

    handleQ5bNext() {
        return 'q6';
    }

    async handleQ6Next() {
        // Validate contact info
        if (!this.validateContactInfo()) {
            return null; // Stay on current state
        }
        
        // Show loading immediately before API call
        this.showLoading();
        
        // Submit quiz and handle results directly
        try {
            await this.submitQuiz();
            // Don't return 'results' - we handle the display manually in submitQuiz
            this.currentState = 'results'; // Update state manually
            this.updateProgress();
            return null; // Don't trigger transitionTo
        } catch (error) {
            console.error('Error submitting quiz:', error);
            // Hide loading on error
            document.getElementById('loading').classList.remove('active');
            alert('Sorry, there was an error processing your quiz. Please try again.');
            return null; // Stay on current state
        }
    }

    // Data collection handlers
    collectQ1Data() {
        const selectedCheckboxes = document.querySelectorAll('#q1 input[type="checkbox"]:checked');
        if (selectedCheckboxes.length > 0) {
            this.responses.countries = Array.from(selectedCheckboxes).map(cb => cb.value);
            // For backward compatibility, also set the first selected country
            this.responses.country = this.responses.countries[0];
            return true;
        }
        return false;
    }

    collectQ2Data() {
        const selected = document.querySelector('#q2 .option.selected');
        if (selected) {
            this.responses.knows_universities = selected.getAttribute('data-value') === 'yes';
            return true;
        }
        return false;
    }

    collectQ2bData() {
        // Collect selected universities from the autocomplete component
        if (typeof universitySearch !== 'undefined' && universitySearch) {
            const selectedUniversities = universitySearch.getSelectedUniversities();
            this.responses.target_universities = selectedUniversities.map(uni => uni.name).join(', ');
            this.responses.target_universities_data = selectedUniversities; // Store full data for future use
            return true; // Optional field - always allow continuation
        }
        
        // Fallback to text input if university search is not available
        const universities = document.getElementById('universities')?.value?.trim() || '';
        this.responses.target_universities = universities;
        return true; // Optional field
    }

    collectQ3Data() {
        const dropdown = document.getElementById('timeline-select');
        if (dropdown && dropdown.value) {
            this.responses.test_urgency = dropdown.value;
            return true;
        }
        return false;
    }

    collectQ4Data() {
        const dropdown = document.getElementById('format-select');
        if (dropdown && dropdown.value) {
            this.responses.test_mode = dropdown.value;
            return true;
        }
        return false;
    }

    collectQ5Data() {
        const selected = document.querySelector('#q5 .option.selected');
        if (selected) {
            this.responses.test_location_preference = selected.getAttribute('data-value');
            return true;
        }
        return false;
    }

    collectQ5bData() {
        const location = document.getElementById('testLocation').value.trim();
        this.responses.test_location = location;
        return true; // Optional field
    }

    collectQ6Data() {
        const name = document.getElementById('userName').value.trim();
        const email = document.getElementById('userEmail').value.trim();
        const phone = document.getElementById('userPhone').value.trim();
        
        if (name && email && this.isValidEmail(email)) {
            this.responses.name = name;
            this.responses.email = email;
            this.responses.phone = phone;
            return true;
        }
        return false;
    }

    // Back navigation method
    previous() {
        const previousState = this.getPreviousState();
        if (previousState) {
            this.transitionTo(previousState);
            return true;
        }
        return false;
    }

    getPreviousState() {
        const stateFlow = {
            'q2': 'q1',
            'q2b': 'q2',
            'q3': this.responses.knows_universities ? 'q2b' : 'q2',
            'q4': 'q3',
            'q5': 'q4',
            'q5b': 'q5',
            'q6': this.responses.test_location_preference === 'home' ? 'q5' : 'q5b'
        };
        
        return stateFlow[this.currentState] || null;
    }

    // Main navigation method
    async next() {
        const currentConfig = this.stateConfig[this.currentState];
        if (!currentConfig) {
            console.error('Invalid state:', this.currentState);
            return false;
        }

        // Collect data from current state
        if (currentConfig.collect && !currentConfig.collect()) {
            // Data collection failed, show error or stay on current state
            this.showValidationError();
            return false;
        }

        // Clear any previous validation errors
        this.clearValidationError();

        // Determine next state
        const nextState = await currentConfig.next();
        if (!nextState) {
            // Stay on current state (validation failed or error occurred)
            return false;
        }

        // Transition to next state
        this.transitionTo(nextState);
        return true;
    }

    transitionTo(newState) {
        const newConfig = this.stateConfig[newState];
        if (!newConfig) {
            console.error('Invalid next state:', newState);
            return;
        }

        // Hide current state
        const currentElement = document.getElementById(this.stateConfig[this.currentState].element);
        if (currentElement) {
            currentElement.classList.remove('active');
        }

        // Show new state
        const newElement = document.getElementById(newConfig.element);
        if (newElement) {
            newElement.classList.add('active');
        }

        // Update current state
        this.currentState = newState;

        // Update progress
        this.updateProgress();

        // Handle special cases for results
        if (newState === 'results') {
            console.log('Transitioning to results state'); // Debug log
            // Loading is already shown by handleQ6Next, just ensure results element is ready
            if (newElement) {
                newElement.classList.remove('active');
            }
        }
    }

    showLoading() {
        console.log('showLoading called - hiding current question and showing spinner'); // Debug log
        
        // Hide current active question
        const currentElement = document.getElementById(this.stateConfig[this.currentState].element);
        if (currentElement) {
            currentElement.classList.remove('active');
        }
        
        // Hide all question containers to be safe
        document.querySelectorAll('.question-container').forEach(q => {
            q.classList.remove('active');
        });
        
        const resultsElement = document.getElementById('results');
        const loadingElement = document.getElementById('loading');
        
        // Hide results and show loading
        if (resultsElement) {
            resultsElement.classList.remove('active');
        }
        
        if (loadingElement) {
            loadingElement.classList.add('active');
        }
    }

    displayResults(recommendations) {
        console.log('displayResults called'); // Debug log
        
        // Hide loading spinner and show results
        const loadingElement = document.getElementById('loading');
        const resultsElement = document.getElementById('results');
        
        // Simply hide loading and show results
        if (loadingElement) {
            loadingElement.classList.remove('active');
        }
        
        if (resultsElement) {
            resultsElement.classList.add('active');
        }
        
        const testsContainer = document.getElementById('recommendedTests');
        const notesContainer = document.getElementById('notesSection');
        
        if (!testsContainer || !notesContainer) {
            console.error('Results container elements not found');
            return;
        }
        
        // Check if we have detailed recommendations (from advanced engine)
        if (recommendations.detailed_recommendations && recommendations.detailed_recommendations.length > 0) {
            this.displayEnhancedResults(recommendations, testsContainer, notesContainer);
        } else {
            // Fallback to simple results display
            this.displaySimpleResults(recommendations, testsContainer, notesContainer);
        }
        
        // Update progress
        this.updateProgress();
        
        console.log('displayResults completed - results should now be visible'); // Debug log
    }
    
    displayEnhancedResults(recommendations, testsContainer, notesContainer) {
        // Create enhanced test cards with detailed information
        testsContainer.innerHTML = `
            <div class="results-header">
                <h3>Your Personalized Test Recommendations</h3>
                <div class="confidence-score">
                    <span class="confidence-label">Confidence Score:</span>
                    <span class="confidence-value">${Math.round((recommendations.confidence_score || 0.7) * 100)}%</span>
                </div>
            </div>
        `;
        
        recommendations.detailed_recommendations.forEach((test, index) => {
            const isTopChoice = index === 0;
            const rankLabel = index === 0 ? 'Best Match' : index === 1 ? '2nd Choice' : `${index + 1}rd Choice`;
            
            testsContainer.innerHTML += `
                <div class="enhanced-test-card ${isTopChoice ? 'top-choice' : ''}">
                    <div class="test-card-header">
                        <div class="test-rank">${rankLabel}</div>
                        <div class="test-title">
                            <h4>${test.test_name}</h4>
                            <div class="test-subtitle">${test.full_name}</div>
                        </div>
                        <div class="test-score">
                            <div class="score-circle">
                                <span class="score-value">${Math.round(test.score * 100)}</span>
                                <span class="score-label">Score</span>
                            </div>
                        </div>
                    </div>
                    
                    <div class="test-details">
                        <div class="test-info-grid">
                            <div class="info-item">
                                <span class="info-label">Cost:</span>
                                <span class="info-value">$${test.estimated_cost}</span>
                            </div>
                            <div class="info-item">
                                <span class="info-label">Difficulty:</span>
                                <span class="info-value">${'★'.repeat(test.difficulty_level)}${'☆'.repeat(5 - test.difficulty_level)}</span>
                            </div>
                            <div class="info-item">
                                <span class="info-label">Prep Time:</span>
                                <span class="info-value">${test.preparation_time}</span>
                            </div>
                        </div>
                        
                        ${test.country_acceptance_rates && Object.keys(test.country_acceptance_rates).length > 0 ? `
                            <div class="acceptance-rates">
                                <h5>Acceptance Rates in Your Target Countries:</h5>
                                <div class="acceptance-grid">
                                    ${Object.entries(test.country_acceptance_rates).map(([country, rate]) => `
                                        <div class="acceptance-item">
                                            <span class="country-name">${country}:</span>
                                            <span class="acceptance-rate">${rate}%</span>
                                        </div>
                                    `).join('')}
                                </div>
                            </div>
                        ` : ''}
                        
                        <div class="pros-cons">
                            <div class="pros">
                                <h5>Advantages:</h5>
                                <ul>
                                    ${test.pros.slice(0, 3).map(pro => `<li>${pro}</li>`).join('')}
                                </ul>
                            </div>
                            <div class="cons">
                                <h5>Considerations:</h5>
                                <ul>
                                    ${test.cons.slice(0, 3).map(con => `<li>${con}</li>`).join('')}
                                </ul>
                            </div>
                        </div>
                        
                        ${test.reasoning && test.reasoning.length > 0 ? `
                            <div class="test-reasoning">
                                <h5>Why this test fits you:</h5>
                                <ul class="reasoning-list">
                                    ${test.reasoning.map(reason => `<li>${reason}</li>`).join('')}
                                </ul>
                            </div>
                        ` : ''}
                        
                        ${test.partner_services && test.partner_services.length > 0 ? `
                            <div class="partner-services">
                                <h5>Special Offers & Services:</h5>
                                ${test.partner_services.map(service => `
                                    <div class="service-item">
                                        <div class="service-info">
                                            <strong>${service.service_name}</strong>
                                            <p>${service.description}</p>
                                            ${service.voucher_code ? `<div class="voucher-code">Code: <strong>${service.voucher_code}</strong></div>` : ''}
                                        </div>
                                        <a href="${service.service_url}" target="_blank" class="service-cta">
                                            ${service.call_to_action}
                                        </a>
                                    </div>
                                `).join('')}
                            </div>
                        ` : ''}
                    </div>
                </div>
            `;
        });
        
        // Display enhanced notes and insights
        if (recommendations.notes && recommendations.notes.length > 0) {
            notesContainer.innerHTML = `
                <div class="insights-section">
                    <h4>Important Insights & Tips</h4>
                    ${recommendations.notes.map(note => {
                        const isDiscount = note.includes('💰') || note.includes('discount');
                        const isInsight = note.includes('💡') || note.includes('Myth');
                        const noteClass = isDiscount ? 'note-item discount-note' : 
                                         isInsight ? 'note-item insight-note' : 'note-item';
                        return `<div class="${noteClass}">${note}</div>`;
                    }).join('')}
                </div>
            `;
        }
        
        // Add overall reasoning if available
        if (recommendations.reasoning) {
            notesContainer.innerHTML += `
                <div class="overall-reasoning">
                    <h4>Recommendation Summary</h4>
                    <div class="reasoning-text">${recommendations.reasoning}</div>
                </div>
            `;
        }
    }
    
    displaySimpleResults(recommendations, testsContainer, notesContainer) {
        // Fallback to simple display for backward compatibility
        testsContainer.innerHTML = '<h3 style="margin-bottom: 15px; color: #2c3e50;">Recommended Tests for You:</h3>';
        recommendations.recommended_tests.forEach(test => {
            testsContainer.innerHTML += `<div class="test-item">${test}</div>`;
        });
        
        // Display notes
        if (recommendations.notes && recommendations.notes.length > 0) {
            notesContainer.innerHTML = '<h4 style="margin-bottom: 10px; color: #2c3e50;">Important Information:</h4>';
            recommendations.notes.forEach(note => {
                const isDiscount = note.includes('GALVANIZE2025');
                const noteClass = isDiscount ? 'note-item discount-note' : 'note-item';
                notesContainer.innerHTML += `<div class="${noteClass}">${note}</div>`;
            });
        }
    }

    async submitQuiz() {
        console.log('submitQuiz started'); // Debug log
        
        try {
            const response = await fetch('/api/submit-quiz', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(this.responses)
            });
            
            console.log('API response received:', response.status); // Debug log
            
            if (!response.ok) {
                throw new Error(`Failed to submit quiz: ${response.status}`);
            }
            
            const result = await response.json();
            console.log('API result:', result); // Debug log
            
            this.displayResults(result.recommendations);
        } catch (error) {
            console.error('submitQuiz error:', error); // Debug log
            // Hide loading even if there's an error
            document.getElementById('loading').classList.remove('active');
            alert('Sorry, there was an error processing your quiz. Please try again.');
        }
    }

    validateContactInfo() {
        const name = document.getElementById('userName').value.trim();
        const email = document.getElementById('userEmail').value.trim();
        
        if (!name || !email) {
            this.showError('Name and email are required fields.');
            return false;
        }
        
        if (!this.isValidEmail(email)) {
            this.showError('Please enter a valid email address.');
            return false;
        }
        
        return true;
    }

    isValidEmail(email) {
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return emailRegex.test(email);
    }

    showValidationError() {
        // Show generic validation error based on current state
        const messages = {
            'q1': 'Please select at least one country.',
            'q2': 'Please select an option.',
            'q3': 'Please select your timeline.',
            'q4': 'Please select your preferred test format.',
            'q5': 'Please select your test location preference.',
            'q6': 'Please fill in all required fields.'
        };
        
        const message = messages[this.currentState] || 'Please complete this step.';
        this.showError(message);
    }

    showError(message) {
        const errorDiv = document.getElementById('contactError') || this.createErrorDiv();
        errorDiv.textContent = message;
        errorDiv.style.display = 'block';
    }

    clearValidationError() {
        const errorDiv = document.getElementById('contactError');
        if (errorDiv) {
            errorDiv.textContent = '';
            errorDiv.style.display = 'none';
        }
    }

    createErrorDiv() {
        const errorDiv = document.createElement('div');
        errorDiv.id = 'contactError';
        errorDiv.className = 'error-message';
        
        // Insert after current question
        const currentElement = document.getElementById(this.stateConfig[this.currentState].element);
        if (currentElement) {
            currentElement.appendChild(errorDiv);
        }
        
        return errorDiv;
    }

    updateProgress() {
        const currentStep = this.stateConfig[this.currentState].step;
        const totalSteps = 7;
        const progress = ((currentStep - 1) / (totalSteps - 1)) * 100;
        document.getElementById('progressFill').style.width = `${progress}%`;
    }

    reset() {
        this.currentState = 'q1';
        this.responses = {};
        
        // Reset UI
        document.querySelectorAll('.question-container, .loading, .results').forEach(el => {
            el.classList.remove('active');
        });
        document.getElementById('q1').classList.add('active');
        
        // Reset form inputs
        document.querySelectorAll('.input-field').forEach(input => input.value = '');
        document.querySelectorAll('.option').forEach(option => option.classList.remove('selected'));
        document.querySelectorAll('.checkbox-option').forEach(option => option.classList.remove('selected'));
        document.querySelectorAll('input[type="checkbox"]').forEach(checkbox => checkbox.checked = false);
        document.querySelectorAll('.dropdown-select').forEach(dropdown => {
            dropdown.value = '';
            dropdown.classList.remove('selected');
        });
        document.querySelectorAll('.btn:not(.btn-secondary)').forEach(btn => btn.disabled = true);
        document.getElementById('nextBtn1').disabled = true;
        
        this.clearValidationError();
        this.updateProgress();
    }

    // Method to handle option selection (for radio-button style questions)
    selectOption(questionId, value) {
        const container = document.getElementById(questionId);
        if (!container) return;
        
        // Remove selected class from all options in this question
        container.querySelectorAll('.option').forEach(opt => opt.classList.remove('selected'));
        
        // Add selected class to the option with this value
        const selectedOption = container.querySelector(`[data-value="${value}"]`);
        if (selectedOption) {
            selectedOption.classList.add('selected');
            
            // Enable next button
            const nextBtn = container.querySelector('.btn');
            if (nextBtn) {
                nextBtn.disabled = false;
            }
        }
        
        // Store response immediately for proper state management
        this.storeOptionResponse(questionId, value);
    }

    // Method to handle checkbox selection (for multi-select questions)
    toggleCheckbox(questionId, checkboxElement) {
        const container = document.getElementById(questionId);
        if (!container) return;
        
        const checkboxOption = checkboxElement.closest('.checkbox-option');
        const isChecked = checkboxElement.checked;
        
        // Toggle visual state
        if (isChecked) {
            checkboxOption.classList.add('selected');
        } else {
            checkboxOption.classList.remove('selected');
        }
        
        // Check if any checkboxes are selected to enable/disable button
        const selectedCheckboxes = container.querySelectorAll('input[type="checkbox"]:checked');
        const nextBtn = container.querySelector('.btn');
        if (nextBtn) {
            nextBtn.disabled = selectedCheckboxes.length === 0;
        }
        
        // For Q1, store the countries array immediately
        if (questionId === 'q1') {
            const selectedValues = Array.from(selectedCheckboxes).map(cb => cb.value);
            this.responses.countries = selectedValues;
            this.responses.country = selectedValues[0] || null; // For backward compatibility
        }
    }

    // Method to handle dropdown selection
    handleDropdownChange(questionId, selectElement) {
        const container = document.getElementById(questionId);
        if (!container) return;
        
        const isSelected = selectElement.value !== '';
        
        // Toggle visual state
        if (isSelected) {
            selectElement.classList.add('selected');
        } else {
            selectElement.classList.remove('selected');
        }
        
        // Enable/disable continue button
        const nextBtn = container.querySelector('.btn');
        if (nextBtn) {
            nextBtn.disabled = !isSelected;
        }
        
        // Store response immediately based on question
        if (questionId === 'q3') {
            this.responses.test_urgency = selectElement.value;
        } else if (questionId === 'q4') {
            this.responses.test_mode = selectElement.value;
        }
    }

    storeOptionResponse(questionId, value) {
        switch(questionId) {
            case 'q1':
                this.responses.country = value;
                break;
            case 'q2':
                this.responses.knows_universities = value === 'yes';
                break;
            case 'q3':
                this.responses.test_urgency = value;
                break;
            case 'q4':
                this.responses.test_mode = value;
                break;
            case 'q5':
                this.responses.test_location_preference = value;
                break;
        }
    }
}

// Export for testing
if (typeof module !== 'undefined' && module.exports) {
    module.exports = QuizStateMachine;
}