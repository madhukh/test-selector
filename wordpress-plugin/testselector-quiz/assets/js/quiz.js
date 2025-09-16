// TestSelector Quiz JavaScript
(function($) {
    'use strict';
    
    let quizState = {
        sessionId: null,
        currentQuestion: null,
        answers: {},
        progress: 0,
        leadCaptured: false
    };
    
    // Initialize quiz when document is ready
    $(document).ready(function() {
        if ($('#testselector-quiz-container').length > 0) {
            initializeQuiz();
        }
    });
    
    // Start the quiz
    function initializeQuiz() {
        // Hide loading, show quiz content
        setTimeout(function() {
            startQuiz();
        }, 500);
    }
    
    // Call API to start quiz session
    async function startQuiz() {
        try {
            const response = await fetch(`${testselector_ajax.api_url}/api/v1/quiz/start`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                }
            });
            
            const data = await response.json();
            quizState.sessionId = data.session_id;
            quizState.currentQuestion = data.first_question;
            
            // Hide loading, show quiz
            $('.quiz-loading').fadeOut();
            $('#quiz-content').fadeIn();
            
            // Display first question
            displayQuestion(data.first_question);
            
        } catch (error) {
            console.error('Error starting quiz:', error);
            showError('Unable to load quiz. Please try again.');
        }
    }
    
    // Display a question
    function displayQuestion(question) {
        $('.question-text').text(question.text);
        
        // Clear previous options
        $('.options-container').empty();
        
        // Add new options
        question.options.forEach(function(option, index) {
            const optionHtml = `
                <div class="quiz-option" data-value="${option}">
                    <input type="radio" id="option-${index}" name="quiz-option" value="${option}">
                    <label for="option-${index}">${option}</label>
                </div>
            `;
            $('.options-container').append(optionHtml);
        });
        
        // Handle option selection
        $('.quiz-option').on('click', function() {
            $('.quiz-option').removeClass('selected');
            $(this).addClass('selected');
            $(this).find('input').prop('checked', true);
            $('#next-btn').prop('disabled', false);
        });
    }
    
    // Handle next button click
    $('#next-btn').on('click', async function() {
        const selectedValue = $('input[name="quiz-option"]:checked').val();
        
        if (!selectedValue) return;
        
        // Store answer
        quizState.answers[quizState.currentQuestion.id] = selectedValue;
        
        // Submit answer to API
        try {
            const response = await fetch(`${testselector_ajax.api_url}/api/v1/quiz/answer`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    session_id: quizState.sessionId,
                    question_id: quizState.currentQuestion.id,
                    answer: selectedValue
                })
            });
            
            const data = await response.json();
            
            // Update progress
            updateProgress(data.progress);
            
            if (data.next_question) {
                // Show next question
                quizState.currentQuestion = data.next_question;
                displayQuestion(data.next_question);
                $('#next-btn').prop('disabled', true);
            } else {
                // Quiz complete - show lead capture
                showLeadCaptureForm();
            }
            
        } catch (error) {
            console.error('Error submitting answer:', error);
            showError('Unable to submit answer. Please try again.');
        }
    });
    
    // Update progress bar
    function updateProgress(progress) {
        const percentage = Math.round(progress * 100);
        $('.progress-fill').css('width', percentage + '%');
        
        const currentQ = Object.keys(quizState.answers).length + 1;
        $('.progress-text').text(`Question ${currentQ} of 7`);
    }
    
    // Show Zoho lead capture form
    function showLeadCaptureForm() {
        $('#quiz-content').hide();
        $('#lead-capture-modal').fadeIn();
        
        // Load Zoho form
        const formId = $('#zoho-form-container').data('form-id');
        if (formId) {
            loadZohoForm(formId);
        } else {
            // Fallback to simple form if Zoho form ID not configured
            showSimpleLeadForm();
        }
    }
    
    // Load Zoho form iframe
    function loadZohoForm(formId) {
        const zohoFormUrl = `https://forms.zohopublic.com/testselector/form/${formId}/formperma/${formId}`;
        const iframeHtml = `
            <iframe src="${zohoFormUrl}" 
                    width="100%" 
                    height="500" 
                    frameborder="0" 
                    id="zoho-form-iframe">
            </iframe>
        `;
        $('#zoho-form-container').html(iframeHtml);
        
        // Listen for form submission (Zoho will redirect or show success message)
        setTimeout(function() {
            checkZohoFormCompletion();
        }, 2000);
    }
    
    // Fallback simple lead form
    function showSimpleLeadForm() {
        const formHtml = `
            <form id="simple-lead-form">
                <div class="form-group">
                    <label>Email *</label>
                    <input type="email" id="lead-email" required>
                </div>
                <div class="form-group">
                    <label>Mobile Number *</label>
                    <input type="tel" id="lead-mobile" required>
                </div>
                <div class="form-group">
                    <label>
                        <input type="checkbox" id="whatsapp-consent">
                        Send me study tips on WhatsApp
                    </label>
                </div>
                <button type="submit" class="quiz-btn primary">Get My Recommendations</button>
            </form>
        `;
        $('#zoho-form-container').html(formHtml);
        
        $('#simple-lead-form').on('submit', function(e) {
            e.preventDefault();
            quizState.leadCaptured = true;
            showResults();
        });
    }
    
    // Check if Zoho form was submitted
    function checkZohoFormCompletion() {
        // This would need to be configured based on Zoho's callback mechanism
        // For now, add a continue button
        const continueBtn = '<button id="show-results-btn" class="quiz-btn primary">Show My Results</button>';
        $('#lead-capture-modal .modal-content').append(continueBtn);
        
        $('#show-results-btn').on('click', function() {
            quizState.leadCaptured = true;
            showResults();
        });
    }
    
    // Show quiz results
    async function showResults() {
        $('#lead-capture-modal').hide();
        $('#results-container').fadeIn();
        
        try {
            const response = await fetch(`${testselector_ajax.api_url}/api/v1/quiz/results/${quizState.sessionId}`);
            const data = await response.json();
            
            displayRecommendations(data.recommendations);
            displayGalvanizeCourses(data.recommendations[0].test);
            
        } catch (error) {
            console.error('Error fetching results:', error);
            showError('Unable to load results. Please try again.');
        }
    }
    
    // Display test recommendations
    function displayRecommendations(recommendations) {
        let html = '';
        
        recommendations.forEach(function(rec, index) {
            const confidence = Math.round(rec.confidence * 100);
            html += `
                <div class="recommendation-card ${index === 0 ? 'primary' : 'secondary'}">
                    <h3>${rec.test}</h3>
                    <div class="confidence-meter">
                        <span>Match: ${confidence}%</span>
                        <div class="meter-bar">
                            <div class="meter-fill" style="width: ${confidence}%;"></div>
                        </div>
                    </div>
                    <ul class="reasons">
                        ${rec.reasons.map(r => `<li>${r}</li>`).join('')}
                    </ul>
                </div>
            `;
        });
        
        $('.recommendations-list').html(html);
    }
    
    // Display Galvanize courses
    function displayGalvanizeCourses(testType) {
        // Mock Galvanize courses - would be fetched from API
        const courses = [
            {
                name: `${testType} Complete Preparation`,
                price: '$499',
                duration: '8 weeks',
                features: ['Live Classes', 'Practice Tests', '1-on-1 Tutoring'],
                url: 'https://galvanizetestprep.com'
            },
            {
                name: `${testType} Express Course`,
                price: '$299',
                duration: '4 weeks',
                features: ['Self-Paced', 'Mock Tests', 'Score Guarantee'],
                url: 'https://galvanizetestprep.com'
            }
        ];
        
        let html = '';
        courses.forEach(function(course) {
            html += `
                <div class="course-card">
                    <h4>${course.name}</h4>
                    <div class="course-price">${course.price}</div>
                    <div class="course-duration">${course.duration}</div>
                    <ul class="course-features">
                        ${course.features.map(f => `<li>${f}</li>`).join('')}
                    </ul>
                    <a href="${course.url}" target="_blank" class="course-btn">Start Learning</a>
                </div>
            `;
        });
        
        $('.courses-grid').html(html);
    }
    
    // Show error message
    function showError(message) {
        alert(message); // Replace with better error UI
    }
    
})(jQuery);