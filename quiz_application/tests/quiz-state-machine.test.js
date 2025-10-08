/**
 * Unit Tests for Quiz State Machine
 * Run with: node quiz-state-machine.test.js
 */

// Mock DOM for testing
global.document = {
    getElementById: function(id) {
        return this.elements[id] || null;
    },
    querySelector: function(selector) {
        // Simple mock - in real tests you'd use jsdom
        return this.mockElement;
    },
    querySelectorAll: function(selector) {
        return this.mockElements || [];
    },
    createElement: function(tag) {
        return { id: null, className: '', textContent: '', style: {} };
    },
    elements: {},
    mockElement: null,
    mockElements: []
};

// Mock fetch for testing
global.fetch = async function(url, options) {
    if (url === '/api/submit-quiz') {
        return {
            ok: true,
            json: async () => ({
                recommendations: {
                    recommended_tests: ['TOEFL', 'IELTS'],
                    notes: ['Test note']
                }
            })
        };
    }
    throw new Error('Mock fetch: Unknown URL');
};

const QuizStateMachine = require('../static/quiz-state-machine.js');

class TestSuite {
    constructor() {
        this.tests = [];
        this.passed = 0;
        this.failed = 0;
    }

    test(name, fn) {
        this.tests.push({ name, fn });
    }

    async run() {
        console.log('🧪 Running Quiz State Machine Tests\n');
        
        for (const test of this.tests) {
            try {
                await test.fn();
                console.log(`✅ ${test.name}`);
                this.passed++;
            } catch (error) {
                console.log(`❌ ${test.name}: ${error.message}`);
                this.failed++;
            }
        }
        
        console.log(`\n📊 Results: ${this.passed} passed, ${this.failed} failed`);
        
        if (this.failed > 0) {
            process.exit(1);
        }
    }

    assert(condition, message) {
        if (!condition) {
            throw new Error(message || 'Assertion failed');
        }
    }

    assertEquals(actual, expected, message) {
        if (actual !== expected) {
            throw new Error(message || `Expected ${expected}, got ${actual}`);
        }
    }
}

const suite = new TestSuite();

// Test: Initial state
suite.test('Initial state should be q1', () => {
    const quiz = new QuizStateMachine();
    suite.assertEquals(quiz.currentState, 'q1', 'Initial state should be q1');
    suite.assert(Object.keys(quiz.responses).length === 0, 'Initial responses should be empty');
});

// Test: State configuration
suite.test('All states should have proper configuration', () => {
    const quiz = new QuizStateMachine();
    const requiredStates = ['q1', 'q2', 'q2b', 'q3', 'q4', 'q5', 'q5b', 'q6', 'results'];
    
    for (const state of requiredStates) {
        suite.assert(quiz.stateConfig[state], `State ${state} should be configured`);
        suite.assert(quiz.stateConfig[state].element, `State ${state} should have element`);
        suite.assert(typeof quiz.stateConfig[state].step === 'number', `State ${state} should have step number`);
    }
});

// Test: Q1 flow (Multi-select countries)
suite.test('Q1 should transition to Q2', async () => {
    const quiz = new QuizStateMachine();
    
    // Mock DOM elements
    document.elements.q1 = { classList: { remove: () => {} } };
    document.elements.q2 = { classList: { add: () => {} } };
    document.elements.progressFill = { style: {} };
    
    // Mock selected checkboxes for multi-select
    document.querySelectorAll = (selector) => {
        if (selector === '#q1 input[type="checkbox"]:checked') {
            return [{ value: 'usa' }, { value: 'uk' }];
        }
        return [];
    };
    
    const success = await quiz.next();
    suite.assert(success, 'Q1 should successfully transition');
    suite.assertEquals(quiz.currentState, 'q2', 'Should transition to Q2');
    suite.assert(Array.isArray(quiz.responses.countries), 'Should store countries as array');
    suite.assertEquals(quiz.responses.countries[0], 'usa', 'Should store first country');
    suite.assertEquals(quiz.responses.country, 'usa', 'Should store primary country for backward compatibility');
});

// Test: Q2 branching logic
suite.test('Q2 should branch to Q2b when user knows universities', async () => {
    const quiz = new QuizStateMachine();
    quiz.currentState = 'q2';
    
    // Mock DOM elements
    document.elements.q2 = { classList: { remove: () => {} } };
    document.elements.q2b = { classList: { add: () => {} } };
    document.elements.progressFill = { style: {} };
    
    // Mock "yes" selection
    document.querySelector = () => ({ getAttribute: () => 'yes' });
    
    const success = await quiz.next();
    suite.assert(success, 'Q2 should successfully transition');
    suite.assertEquals(quiz.currentState, 'q2b', 'Should transition to Q2b when user knows universities');
    suite.assert(quiz.responses.knows_universities === true, 'Should store knows_universities as true');
});

suite.test('Q2 should branch to Q3 when user does not know universities', async () => {
    const quiz = new QuizStateMachine();
    quiz.currentState = 'q2';
    
    // Mock DOM elements
    document.elements.q2 = { classList: { remove: () => {} } };
    document.elements.q3 = { classList: { add: () => {} } };
    document.elements.progressFill = { style: {} };
    
    // Mock "no" selection
    document.querySelector = () => ({ getAttribute: () => 'no' });
    
    const success = await quiz.next();
    suite.assert(success, 'Q2 should successfully transition');
    suite.assertEquals(quiz.currentState, 'q3', 'Should transition to Q3 when user does not know universities');
    suite.assert(quiz.responses.knows_universities === false, 'Should store knows_universities as false');
});

// Test: Q2b flow
suite.test('Q2b should transition to Q3', async () => {
    const quiz = new QuizStateMachine();
    quiz.currentState = 'q2b';
    
    // Mock DOM elements
    document.elements.q2b = { classList: { remove: () => {} } };
    document.elements.q3 = { classList: { add: () => {} } };
    document.elements.universities = { value: 'Harvard, MIT' };
    document.elements.progressFill = { style: {} };
    
    const success = await quiz.next();
    suite.assert(success, 'Q2b should successfully transition');
    suite.assertEquals(quiz.currentState, 'q3', 'Should transition to Q3');
    suite.assertEquals(quiz.responses.target_universities, 'Harvard, MIT', 'Should store university input');
});

// Test: Q5 location preference flow - center option
suite.test('Q5 should transition to Q5b when selecting center', async () => {
    const quiz = new QuizStateMachine();
    quiz.currentState = 'q5';
    
    // Mock DOM elements
    document.elements.q5 = { classList: { remove: () => {} } };
    document.elements.q5b = { classList: { add: () => {} } };
    document.elements.progressFill = { style: {} };
    
    // Mock "center" selection
    document.querySelector = () => ({ getAttribute: () => 'center' });
    
    const success = await quiz.next();
    suite.assert(success, 'Q5 should successfully transition');
    suite.assertEquals(quiz.currentState, 'q5b', 'Should transition to Q5b for center option');
    suite.assertEquals(quiz.responses.test_location_preference, 'center', 'Should store location preference');
});

// Test: Q5 location preference flow - home option
suite.test('Q5 should skip Q5b and go to Q6 when selecting home', async () => {
    const quiz = new QuizStateMachine();
    quiz.currentState = 'q5';
    
    // Mock DOM elements
    document.elements.q5 = { classList: { remove: () => {} } };
    document.elements.q6 = { classList: { add: () => {} } };
    document.elements.progressFill = { style: {} };
    
    // Mock "home" selection
    document.querySelector = () => ({ getAttribute: () => 'home' });
    
    const success = await quiz.next();
    suite.assert(success, 'Q5 should successfully transition');
    suite.assertEquals(quiz.currentState, 'q6', 'Should skip Q5b and go directly to Q6 for home option');
    suite.assertEquals(quiz.responses.test_location_preference, 'home', 'Should store location preference');
});

// Test: Q5b city location flow
suite.test('Q5b should collect city location and transition to Q6', async () => {
    const quiz = new QuizStateMachine();
    quiz.currentState = 'q5b';
    
    // Mock DOM elements
    document.elements.q5b = { classList: { remove: () => {} } };
    document.elements.q6 = { classList: { add: () => {} } };
    document.elements.testLocation = { value: 'New York' };
    document.elements.progressFill = { style: {} };
    
    const success = await quiz.next();
    suite.assert(success, 'Q5b should successfully transition');
    suite.assertEquals(quiz.currentState, 'q6', 'Should transition to Q6');
    suite.assertEquals(quiz.responses.test_location, 'New York', 'Should store test location');
});

// Test: Q6 validation
suite.test('Q6 should validate contact info', async () => {
    const quiz = new QuizStateMachine();
    quiz.currentState = 'q6';
    
    // Mock DOM elements with invalid data
    document.elements.userName = { value: '' };
    document.elements.userEmail = { value: 'invalid-email' };
    document.elements.userPhone = { value: '' };
    document.elements.q6 = { appendChild: () => {} }; // Mock appendChild
    
    // Override createErrorDiv to avoid DOM manipulation
    quiz.createErrorDiv = () => ({ textContent: '', style: {} });
    
    const success = await quiz.next();
    suite.assert(!success, 'Q6 should fail validation with invalid data');
    suite.assertEquals(quiz.currentState, 'q6', 'Should stay on Q6 when validation fails');
});

suite.test('Q6 should submit quiz with valid data', async () => {
    const quiz = new QuizStateMachine();
    quiz.currentState = 'q6';
    
    // Mock DOM elements with valid data
    document.elements.userName = { value: 'John Doe' };
    document.elements.userEmail = { value: 'john@example.com' };
    document.elements.userPhone = { value: '1234567890' };
    document.elements.q6 = { classList: { remove: () => {} } };
    document.elements.results = { classList: { add: () => {} } };
    document.elements.loading = { classList: { add: () => {}, remove: () => {} } };
    document.elements.recommendedTests = { innerHTML: '' };
    document.elements.notesSection = { innerHTML: '' };
    document.elements.progressFill = { style: {} };
    
    // Mock successful quiz submission
    quiz.showLoading = () => {};
    quiz.displayResults = () => {};
    
    const success = await quiz.next();
    suite.assert(success, 'Q6 should successfully submit with valid data');
    suite.assertEquals(quiz.currentState, 'results', 'Should transition to results');
    suite.assertEquals(quiz.responses.name, 'John Doe', 'Should store name');
    suite.assertEquals(quiz.responses.email, 'john@example.com', 'Should store email');
});

// Test: Email validation
suite.test('Email validation should work correctly', () => {
    const quiz = new QuizStateMachine();
    
    suite.assert(quiz.isValidEmail('test@example.com'), 'Valid email should pass');
    suite.assert(quiz.isValidEmail('user+tag@domain.co.uk'), 'Complex valid email should pass');
    suite.assert(!quiz.isValidEmail('invalid-email'), 'Invalid email should fail');
    suite.assert(!quiz.isValidEmail('test@'), 'Incomplete email should fail');
    suite.assert(!quiz.isValidEmail('@example.com'), 'Email without user should fail');
});

// Test: Option selection
suite.test('Option selection should work correctly', () => {
    const quiz = new QuizStateMachine();
    
    // Mock DOM for option selection
    const mockOptions = [
        { classList: { remove: () => {} } },
        { classList: { remove: () => {} } }
    ];
    const mockSelectedOption = { classList: { add: () => {} } };
    const mockButton = { disabled: true };
    
    document.elements.q1 = {
        querySelectorAll: () => mockOptions,
        querySelector: () => mockSelectedOption
    };
    document.getElementById = (id) => document.elements[id] || { querySelector: () => mockButton };
    
    quiz.selectOption('q1', 'usa');
    
    suite.assertEquals(quiz.responses.country, 'usa', 'Should store selected option value');
});

// Test: Reset functionality
suite.test('Reset should clear all state', () => {
    const quiz = new QuizStateMachine();
    quiz.currentState = 'q3';
    quiz.responses = { country: 'usa', knows_universities: true };
    
    // Mock DOM elements for reset
    document.querySelectorAll = () => [
        { classList: { remove: () => {} }, value: 'test' },
        { classList: { remove: () => {} }, disabled: false }
    ];
    document.elements.q1 = { classList: { add: () => {} } };
    document.elements.progressFill = { style: {} };
    document.elements.nextBtn1 = { disabled: true };
    
    quiz.clearValidationError = () => {};
    
    quiz.reset();
    
    suite.assertEquals(quiz.currentState, 'q1', 'Should reset to Q1');
    suite.assert(Object.keys(quiz.responses).length === 0, 'Should clear all responses');
});

// Test: Progress calculation
suite.test('Progress should be calculated correctly', () => {
    const quiz = new QuizStateMachine();
    
    document.elements.progressFill = { style: {} };
    
    quiz.currentState = 'q1';
    quiz.updateProgress();
    suite.assertEquals(document.elements.progressFill.style.width, '0%', 'Q1 should be 0% progress');
    
    quiz.currentState = 'q4';
    quiz.updateProgress();
    suite.assertEquals(document.elements.progressFill.style.width, '50%', 'Q4 should be 50% progress');
    
    quiz.currentState = 'results';
    quiz.updateProgress();
    suite.assertEquals(document.elements.progressFill.style.width, '100%', 'Results should be 100% progress');
});

// Run all tests
suite.run().catch(console.error);