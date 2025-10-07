/**
 * Quiz State Machine
 * Manages quiz flow and state transitions in a clean, testable way
 */

class QuizStateMachine {
    constructor() {
        this.currentState = 'q0';
        this.responses = {};
        this.selectedPersona = null;
        this.stateConfig = {
            'q0': {
                element: 'q0',
                next: this.handleQ0Next.bind(this),
                collect: this.collectQ0Data.bind(this),
                step: 1
            },
            'q1': {
                element: 'q1',
                next: this.handleQ1Next.bind(this),
                collect: this.collectQ1Data.bind(this),
                step: 2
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
            // Immigrant persona states
            'qi1': {
                element: 'qi1',
                next: this.handleQi1Next.bind(this),
                collect: this.collectQi1Data.bind(this),
                step: 2
            },
            'qi2': {
                element: 'qi2',
                next: this.handleQi2Next.bind(this),
                collect: this.collectQi2Data.bind(this),
                step: 3
            },
            'qi3': {
                element: 'qi3',
                next: this.handleQi3Next.bind(this),
                collect: this.collectQi3Data.bind(this),
                step: 4
            },
            // Professional persona states
            'qp1': {
                element: 'qp1',
                next: this.handleQp1Next.bind(this),
                collect: this.collectQp1Data.bind(this),
                step: 2
            },
            'qp2': {
                element: 'qp2',
                next: this.handleQp2Next.bind(this),
                collect: this.collectQp2Data.bind(this),
                step: 3
            },
            'qp3': {
                element: 'qp3',
                next: this.handleQp3Next.bind(this),
                collect: this.collectQp3Data.bind(this),
                step: 4
            },
            // Shared states
            'qs1': {
                element: 'qs1',
                next: this.handleQs1Next.bind(this),
                collect: this.collectQs1Data.bind(this),
                step: 5
            },
            'qs2': {
                element: 'qs2',
                next: this.handleQs2Next.bind(this),
                collect: this.collectQs2Data.bind(this),
                step: 6
            },
            'results': {
                element: 'results',
                next: null,
                collect: null,
                step: 8
            }
        };
    }

    // NEW: Initialize wizard UI
    initializeWizard() {
        this.hideAllQuestions();
        this.showCurrentQuestion();
        this.updateProgress();
        this.updateControls();
    }

    hideAllQuestions() {
        document.querySelectorAll('.question-container').forEach(q => {
            q.classList.remove('active');
            q.style.display = 'none';
            q.style.visibility = 'hidden';
            q.style.position = 'absolute';
            q.style.top = '-9999px';
        });
        // Also hide loading and results
        document.getElementById('loading')?.classList.remove('active');
        document.getElementById('results')?.classList.remove('active');
    }

    showCurrentQuestion() {
        const current = document.getElementById(this.currentState);
        if (current) {
            // Reset styles to default/visible state
            current.style.display = 'block';
            current.style.visibility = 'visible';
            current.style.position = 'relative';
            current.style.top = 'auto';
            current.classList.add('active');
        }
    }

    validateCurrentStep() {
        const currentConfig = this.stateConfig[this.currentState];
        if (!currentConfig || !currentConfig.collect) {
            return true; // No validation needed for this step
        }

        // Try to collect data - if successful, step is valid
        try {
            return currentConfig.collect();
        } catch (error) {
            console.warn('Validation error for step:', this.currentState, error);
            return false;
        }
    }

    updateControls() {
        const backBtn = document.getElementById('wizardBack');
        const nextBtn = document.getElementById('wizardNext');
        const submitBtn = document.getElementById('wizardSubmit');

        const isValid = this.validateCurrentStep();
        console.log(`updateControls: state=${this.currentState}, isValid=${isValid}`); // Debug log

        // Enable/disable based on current state and validation
        if (backBtn) backBtn.disabled = this.currentState === 'q0';
        if (nextBtn) {
            nextBtn.disabled = !isValid;
            console.log(`Continue button disabled: ${!isValid}`); // Debug log
        }

        // Show submit button on final step (contact form)
        if (this.currentState === 'q6') {
            if (nextBtn) nextBtn.style.display = 'none';
            if (submitBtn) {
                submitBtn.style.display = 'inline-block';
                submitBtn.disabled = !this.validateCurrentStep();
            }
        } else {
            if (nextBtn) nextBtn.style.display = 'inline-block';
            if (submitBtn) submitBtn.style.display = 'none';
        }

        // Hide controls on loading/results
        const wizardControls = document.getElementById('wizardControls');
        if (wizardControls) {
            if (this.currentState === 'loading' || this.currentState === 'results') {
                wizardControls.style.display = 'none';
            } else {
                wizardControls.style.display = 'block';
            }
        }
    }

    // State transition handlers
    handleQ0Next() {
        // Set persona and update body class for CSS
        this.selectedPersona = this.responses.persona_type;
        document.body.className = `${this.selectedPersona}-mode`;

        // Route to appropriate first question based on persona
        switch(this.selectedPersona) {
            case 'student':
                return 'q1'; // Countries question
            case 'immigrant':
                return 'qi1'; // Target country question
            case 'professional':
                return 'qp1'; // Profession question
            default:
                return 'q1';
        }
    }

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

    // NEW: Persona selection data collection
    collectQ0Data() {
        const selected = document.querySelector('#q0 .option.selected');
        if (selected) {
            this.responses.persona_type = selected.getAttribute('data-value');
            return true;
        }
        return false;
    }

    // NEW: Immigrant persona handlers
    handleQi1Next() { return 'qi2'; }
    handleQi2Next() { return 'qi3'; }
    handleQi3Next() { return 'qs1'; } // Go to shared timeline question

    collectQi1Data() {
        const selected = document.getElementById('immigrant-country-select').value;
        if (selected) {
            this.responses.target_country = selected;
            return true;
        }
        return false;
    }

    collectQi2Data() {
        const selected = document.getElementById('visa-type-select').value;
        if (selected) {
            this.responses.visa_type = selected;
            return true;
        }
        return false;
    }

    collectQi3Data() {
        const value = document.getElementById('currentCountry').value.trim();
        if (value) {
            this.responses.current_country = value;
            return true;
        }
        return false;
    }

    // NEW: Professional persona handlers
    handleQp1Next() { return 'qp2'; }
    handleQp2Next() { return 'qp3'; }
    handleQp3Next() { return 'qs1'; } // Go to shared timeline question

    collectQp1Data() {
        const selected = document.getElementById('profession-select').value;
        if (selected) {
            this.responses.profession = selected;
            return true;
        }
        return false;
    }

    collectQp2Data() {
        const selected = document.getElementById('target-state-select').value;
        if (selected) {
            this.responses.target_state = selected;
            return true;
        }
        return false;
    }

    collectQp3Data() {
        const value = document.getElementById('educationCountry').value.trim();
        if (value) {
            this.responses.education_country = value;
            return true;
        }
        return false;
    }

    // NEW: Shared question handlers
    handleQs1Next() { return 'qs2'; }
    handleQs2Next() { return 'q6'; } // Go to contact form

    collectQs1Data() {
        const selected = document.getElementById('shared-timeline-select').value;
        if (selected) {
            this.responses.timeline = selected;
            return true;
        }
        return false;
    }

    collectQs2Data() {
        const selected = document.querySelector('#qs2 .option.selected');
        if (selected) {
            this.responses.test_experience = selected.getAttribute('data-value');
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
            // Student flow
            'q1': 'q0',
            'q2': 'q1',
            'q2b': 'q2',
            'q3': this.responses.knows_universities ? 'q2b' : 'q2',
            'q4': 'q3',
            'q5': 'q4',
            'q5b': 'q5',

            // Immigrant flow
            'qi1': 'q0',
            'qi2': 'qi1',
            'qi3': 'qi2',

            // Professional flow
            'qp1': 'q0',
            'qp2': 'qp1',
            'qp3': 'qp2',

            // Shared flow
            'qs1': this.getPreviousPersonaState(),
            'qs2': 'qs1',

            // Contact form (from different flows)
            'q6': this.getPreviousContactState()
        };

        return stateFlow[this.currentState] || null;
    }

    getPreviousPersonaState() {
        switch(this.selectedPersona) {
            case 'student': return this.responses.test_location_preference === 'home' ? 'q5' : 'q5b';
            case 'immigrant': return 'qi3';
            case 'professional': return 'qp3';
            default: return 'q0';
        }
    }

    getPreviousContactState() {
        switch(this.selectedPersona) {
            case 'student': return this.responses.test_location_preference === 'home' ? 'q5' : 'q5b';
            case 'immigrant':
            case 'professional': return 'qs2';
            default: return 'q0';
        }
    }

    // Main navigation method
    async next() {
        console.log(`next() called for state: ${this.currentState}`); // Debug log
        const currentConfig = this.stateConfig[this.currentState];
        if (!currentConfig) {
            console.error('Invalid state:', this.currentState);
            return false;
        }

        console.log(`Found config for state: ${this.currentState}`); // Debug log

        // Collect data from current state
        if (currentConfig.collect) {
            console.log(`Attempting to collect data for: ${this.currentState}`); // Debug log
            const collectResult = currentConfig.collect();
            console.log(`Data collection result: ${collectResult}`); // Debug log

            if (!collectResult) {
                // Data collection failed, show error or stay on current state
                console.log('Data collection failed, showing validation error'); // Debug log
                this.showValidationError();
                return false;
            }
        }

        // Clear any previous validation errors
        this.clearValidationError();

        console.log(`Determining next state from: ${this.currentState}`); // Debug log
        // Determine next state
        const nextState = await currentConfig.next();
        console.log(`Next state determined: ${nextState}`); // Debug log

        if (!nextState) {
            // Stay on current state (validation failed or error occurred)
            console.log('No next state returned, staying on current state'); // Debug log
            return false;
        }

        // Transition to next state
        console.log(`Transitioning to: ${nextState}`); // Debug log
        this.transitionTo(nextState);
        return true;
    }

    transitionTo(newState) {
        console.log(`transitionTo called: ${this.currentState} → ${newState}`); // Debug log
        const newConfig = this.stateConfig[newState];
        if (!newConfig) {
            console.error('Invalid next state:', newState);
            return;
        }

        console.log(`Transitioning: ${this.stateConfig[this.currentState].element} → ${newConfig.element}`); // Debug log

        const currentElement = document.getElementById(this.stateConfig[this.currentState].element);
        const newElement = document.getElementById(newConfig.element);

        if (!currentElement || !newElement) {
            console.error('Missing elements for transition');
            return;
        }

        // Start fade out animation for current element
        currentElement.classList.add('transitioning-out');

        setTimeout(() => {
            // Hide current element completely after fade out
            currentElement.classList.remove('active', 'transitioning-out');
            currentElement.style.display = 'none';
            currentElement.style.visibility = 'hidden';
            currentElement.style.position = 'absolute';
            currentElement.style.top = '-9999px';

            // Show new element with fade in animation
            newElement.style.display = 'block';
            newElement.style.visibility = 'visible';
            newElement.style.position = 'relative';
            newElement.style.top = 'auto';
            newElement.classList.add('active', 'transitioning-in');

            // Clean up transition class after animation
            setTimeout(() => {
                newElement.classList.remove('transitioning-in');
            }, 300);

            console.log(`Transition completed: now showing ${newConfig.element}`); // Debug log
        }, 300); // Match fade out duration

        // Update current state
        const oldState = this.currentState;
        this.currentState = newState;
        console.log(`State updated: ${oldState} → ${this.currentState}`); // Debug log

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
        const containerElement = document.querySelector('.container');
        
        // Simply hide loading and show results
        if (loadingElement) {
            loadingElement.classList.remove('active');
        }
        
        if (resultsElement) {
            resultsElement.classList.add('active');
        }
        
        // Expand container for results view
        if (containerElement) {
            containerElement.classList.add('showing-results');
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
    
    getShortPrepTime(prepTime) {
        // Convert long preparation time text to short format
        if (!prepTime || typeof prepTime !== 'string') return '2-4 weeks'; // Default for undefined/null

        if (prepTime.includes('crash course')) return '1-2 weeks';
        if (prepTime.includes('1-2 weeks')) return '1-2 weeks';
        if (prepTime.includes('2-3 weeks')) return '2-3 weeks';
        if (prepTime.includes('2-4 weeks')) return '2-4 weeks';
        if (prepTime.includes('4-8 weeks')) return '4-8 weeks';
        return '2-4 weeks'; // default
    }
    
    displayEnhancedResults(recommendations, testsContainer, notesContainer) {
        // Build complete HTML structure first
        let cardsHTML = '';
        
        // Create simplified comparison cards
        recommendations.detailed_recommendations.forEach((test, index) => {
            const isTopChoice = index === 0;
            
            cardsHTML += `
                <div class="compact-test-card ${isTopChoice ? 'recommended' : ''}">
                    <div class="card-header">
                        <div class="test-info">
                            <h4>${test.test_name}</h4>
                        </div>
                    </div>
                    
                    <div class="key-metrics">
                        <div class="metric">
                            <div class="metric-value">$${test.estimated_cost}</div>
                            <div class="metric-label">Cost</div>
                        </div>
                        <div class="metric">
                            <div class="metric-value">${'★'.repeat(test.difficulty_level)}</div>
                            <div class="metric-label">Difficulty</div>
                        </div>
                        <div class="metric">
                            <div class="metric-value">${this.getShortPrepTime(test.preparation_time)}</div>
                            <div class="metric-label">Prep Time</div>
                        </div>
                    </div>
                    
                    ${Object.keys(test.country_acceptance_rates || {}).length > 0 ? `
                        <div class="acceptance-summary">
                            University acceptance: ${Object.entries(test.country_acceptance_rates).map(([country, rate]) => 
                                `<span class="country-rate">${rate}% in ${country}</span>`
                            ).join(', ')}
                        </div>
                    ` : ''}
                    
                    ${(test.reasoning || []).length > 0 ? `
                        <div class="recommendation-summary">
                            ${(test.reasoning || []).slice(0, 2).join('. ')}.
                        </div>
                    ` : ''}

                    ${(test.partner_services || []).length > 0 ? `
                        <div class="offers">
                            ${(test.partner_services || []).slice(0, 2).map(service => `
                                <a href="${service.service_url || '#'}" target="_blank" class="offer-button">
                                    ${service.call_to_action || 'Learn More'}
                                </a>
                            `).join('')}
                        </div>
                    ` : ''}
                    
                    <button class="details-toggle" onclick="this.parentElement.classList.toggle('expanded')">
                        <span class="show-more">Show Details</span>
                        <span class="show-less">Show Less</span>
                    </button>
                    
                    <div class="expanded-details">
                        <div class="full-description">
                            <p><strong>${test.full_name || test.test_name}</strong></p>
                            ${(test.reasoning || []).length > 0 ? `<p><em>Why we recommend this:</em> ${(test.reasoning || []).join(', ')}</p>` : ''}
                        </div>
                        
                        <div class="detailed-pros-cons">
                            <div class="detailed-pros">
                                <h6>Advantages:</h6>
                                <ul>${(test.pros || []).slice(0, 4).map(pro => `<li>${pro}</li>`).join('')}</ul>
                            </div>
                            <div class="detailed-cons">
                                <h6>Considerations:</h6>
                                <ul>${(test.cons || []).slice(0, 3).map(con => `<li>${con}</li>`).join('')}</ul>
                            </div>
                        </div>
                    </div>
                </div>
            `;
        });
        
        // Set complete HTML structure in one go
        testsContainer.innerHTML = `
            <div class="comparison-grid">
                ${cardsHTML}
            </div>
        `;
        
        // Clear notes container since we're not showing insights anymore
        notesContainer.innerHTML = '';
    }
    
    displaySimpleResults(recommendations, testsContainer, notesContainer) {
        // Simple fallback when detailed recommendations unavailable
        testsContainer.innerHTML = `
            <div class="simple-results">
                <h3>Basic Test Recommendations</h3>
                ${recommendations.recommended_tests.map(test => 
                    `<div class="simple-test-item">${test}</div>`
                ).join('')}
            </div>
        `;
        
        // Clear notes container for simple results too
        notesContainer.innerHTML = '';
    }

    async submitQuiz() {
        console.log('submitQuiz started with responses:', this.responses); // Debug log

        try {
            console.log('Sending request to /api/submit-quiz...'); // Debug log
            const response = await fetch('/api/submit-quiz', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(this.responses)
            });

            console.log('API response received:', response.status, response.ok); // Debug log

            if (!response.ok) {
                const errorText = await response.text();
                console.error('API error response:', errorText);
                throw new Error(`Failed to submit quiz: ${response.status} - ${errorText}`);
            }

            console.log('Parsing response JSON...'); // Debug log
            const result = await response.json();
            console.log('API result parsed successfully:', result); // Debug log

            if (result.success && result.recommendations) {
                console.log('Calling displayResults with recommendations...'); // Debug log
                this.displayResults(result.recommendations);
            } else {
                throw new Error('Invalid response format: missing success or recommendations');
            }
        } catch (error) {
            console.error('submitQuiz error details:', error); // Debug log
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
        this.currentState = 'q0';
        this.responses = {};
        this.selectedPersona = null;

        // Reset body class
        document.body.className = '';

        // Reset UI
        document.querySelectorAll('.question-container, .loading, .results').forEach(el => {
            el.classList.remove('active');
        });

        // Remove showing-results class
        const containerElement = document.querySelector('.container');
        if (containerElement) {
            containerElement.classList.remove('showing-results');
        }

        // Start from persona selection
        document.getElementById('q0').classList.add('active');
        
        // Reset form inputs
        document.querySelectorAll('.input-field').forEach(input => input.value = '');
        document.querySelectorAll('.option').forEach(option => option.classList.remove('selected'));
        document.querySelectorAll('.checkbox-option').forEach(option => option.classList.remove('selected'));
        document.querySelectorAll('input[type="checkbox"]').forEach(checkbox => checkbox.checked = false);
        document.querySelectorAll('.dropdown-select').forEach(dropdown => {
            dropdown.value = '';
            dropdown.classList.remove('selected');
        });
        // Reset navigation buttons
        const backBtn = document.getElementById('wizardBack');
        const nextBtn = document.getElementById('wizardNext');
        const submitBtn = document.getElementById('wizardSubmit');

        if (backBtn) backBtn.disabled = true;
        if (nextBtn) nextBtn.disabled = true;
        if (submitBtn) submitBtn.style.display = 'none';
        
        this.clearValidationError();
        this.updateProgress();
        this.updateControls();
    }

    // Method to handle option selection (for radio-button style questions)
    selectOption(questionId, value) {
        console.log(`selectOption called: ${questionId} = ${value}`); // Debug log
        const container = document.getElementById(questionId);
        if (!container) {
            console.warn(`Container not found for ${questionId}`);
            return;
        }

        // Remove selected class from all options in this question
        container.querySelectorAll('.option').forEach(opt => opt.classList.remove('selected'));

        // Add selected class to the option with this value
        const selectedOption = container.querySelector(`[data-value="${value}"]`);
        if (selectedOption) {
            selectedOption.classList.add('selected');
            console.log(`Option selected: ${value}`); // Debug log

            // Dynamically position the center dot (only for non-persona questions)
            if (!selectedOption.classList.contains('persona-option')) {
                this.positionRadioDot(selectedOption);
            }

            // Enable next button
            const nextBtn = container.querySelector('.btn');
            if (nextBtn) {
                nextBtn.disabled = false;
            }
        }

        // Store response immediately for proper state management
        this.storeResponse(questionId, value);
    }

    // Method to dynamically position radio button center dot
    positionRadioDot(optionElement) {
        // STEP 1: Get option padding (where circle starts)
        const computedStyle = window.getComputedStyle(optionElement);
        const paddingLeft = parseInt(computedStyle.paddingLeft, 10);
        
        // STEP 2: Get circle dimensions from ::before pseudo-element
        const beforeStyle = window.getComputedStyle(optionElement, '::before');
        const contentWidth = parseInt(beforeStyle.width, 10) || 20;
        const borderWidth = parseInt(beforeStyle.borderLeftWidth, 10) || 2;
        
        // STEP 3: Calculate total circle dimensions
        const totalCircleWidth = contentWidth + (2 * borderWidth);
        
        // STEP 4: Calculate center position of the white circle
        const circleCenterPosition = paddingLeft + (totalCircleWidth / 2);
        
        // STEP 5: Calculate where dot's LEFT EDGE should be positioned 
        // (CSS 'left' positions the left edge, not center of the dot)
        const dotWidth = 10; // From CSS: width: 10px
        const dotLeftPosition = circleCenterPosition - (dotWidth / 2);
        
        console.log(`🎯 Radio Button Positioning Fix:
        📍 White circle center: ${circleCenterPosition}px
        📐 Blue dot width: ${dotWidth}px  
        🎯 Blue dot left edge: ${circleCenterPosition}px - ${dotWidth/2}px = ${dotLeftPosition}px
        ✅ This should center the blue dot in the white circle!`);
        
        // Update CSS with the dot's LEFT EDGE position
        this.updateRadioDotCSS(dotLeftPosition);
    }

    // Method to update CSS rule for radio button center dot positioning
    updateRadioDotCSS(leftPosition) {
        let tempStyle = document.getElementById('dynamic-radio-style');
        if (!tempStyle) {
            tempStyle = document.createElement('style');
            tempStyle.id = 'dynamic-radio-style';
            document.head.appendChild(tempStyle);
        }
        
        tempStyle.textContent = `
            .option.selected::after { 
                left: ${leftPosition}px !important; 
                transform: translateY(-50%) !important;
            }
        `;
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

    storeResponse(questionId, value) {
        console.log(`storeResponse called: ${questionId} = ${value}`); // Debug log
        const responseMap = {
            'q0': () => this.responses.persona_type = value,
            'q1': () => this.responses.country = value,
            'q2': () => this.responses.knows_universities = value === 'yes',
            'q3': () => this.responses.test_urgency = value,
            'q4': () => this.responses.test_mode = value,
            'q5': () => this.responses.test_location_preference = value,
            'qs2': () => this.responses.test_experience = value
        };

        if (responseMap[questionId]) {
            responseMap[questionId]();
            console.log(`Response stored: ${questionId} = ${value}`); // Debug log
        } else {
            console.warn(`No response handler for question: ${questionId}`);
        }
    }
}

// Export for testing
if (typeof module !== 'undefined' && module.exports) {
    module.exports = QuizStateMachine;
}