-- Seed Data for English Test Recommendation Quiz
-- Comprehensive test data with pros/cons and country-specific information

-- ============================================================================
-- TESTS DATA
-- ============================================================================

INSERT INTO tests (name, full_name, description, test_type, duration_minutes, scoring_system, max_score, cost_usd, difficulty_level, popularity_score, global_acceptance_rate, supports_home_testing, supports_center_testing, quick_results) VALUES
('TOEFL', 'Test of English as a Foreign Language', 'The most widely accepted English proficiency test worldwide, preferred by US universities and recognized globally.', 'academic', 180, '0-120 scale', 120, 185.00, 4, 95, 98.5, TRUE, TRUE, FALSE),
('IELTS', 'International English Language Testing System', 'British Council administered test, highly preferred in UK, Australia, and Canada. Available in Academic and General Training versions.', 'both', 165, '0-9 bands', 9, 215.00, 4, 90, 96.8, FALSE, TRUE, FALSE),
('IELTS UKVI', 'IELTS for UK Visas and Immigration', 'Special version of IELTS required for UK visa applications and immigration purposes. Taken at approved test centers only.', 'both', 165, '0-9 bands', 9, 230.00, 4, 75, 100.0, FALSE, TRUE, FALSE),
('PTE', 'Pearson Test of English Academic', 'Computer-based English test for university admission, study, and immigration. Features AI-scored integrated tasks, continuous 2-hour session, and fast 48-hour results. Available at authorized centers and online.', 'academic', 120, '10-90 scale', 90, 215.00, 3, 70, 85.2, TRUE, TRUE, TRUE),
('PTE UKVI', 'PTE Academic UKVI / PTE Core', 'UK visa & immigration approved variant of PTE Academic. Same structure as PTE Academic but taken at UKVI-approved centers with stricter proctoring standards. Required for UK visa applications.', 'both', 120, '10-90 scale', 90, 215.00, 3, 75, 100.0, FALSE, TRUE, TRUE),
('PTE Home', 'PTE Home', 'Fully online English test for UK Home Office visa routes (family/work). Taken entirely from home under remote proctoring with strict environment rules. Tests listening, reading, and speaking skills.', 'general', 90, '10-90 scale', 90, 183.00, 2, 50, 100.0, TRUE, FALSE, TRUE),
('Duolingo', 'Duolingo English Test', 'Fully online adaptive English test taken from home. 60-minute test with adaptive algorithm, AI proctoring, and 48-hour results. Includes adaptive test component and video interview/writing sample. No test centers - available 24/7 on-demand. Growing acceptance worldwide.', 'both', 60, '10-160 scale', 160, 65.00, 2, 75, 80.0, TRUE, FALSE, TRUE);

-- ============================================================================
-- COUNTRIES DATA  
-- ============================================================================

INSERT INTO countries (code, name, region, requires_english_test, preferred_test_types, accepts_home_testing, processing_speed) VALUES
('usa', 'United States', 'North America', TRUE, '["TOEFL", "IELTS", "PTE", "Duolingo"]', TRUE, 'medium'),
('uk', 'United Kingdom', 'Europe', TRUE, '["IELTS UKVI", "IELTS", "TOEFL"]', FALSE, 'medium'),
('canada', 'Canada', 'North America', TRUE, '["TOEFL", "IELTS", "PTE", "Duolingo"]', TRUE, 'fast'),
('australia', 'Australia', 'Oceania', TRUE, '["TOEFL", "IELTS", "PTE", "Duolingo"]', TRUE, 'fast'),
('germany', 'Germany', 'Europe', TRUE, '["TOEFL", "IELTS", "PTE"]', TRUE, 'medium'),
('singapore', 'Singapore', 'Asia', TRUE, '["TOEFL", "IELTS", "PTE", "Duolingo"]', TRUE, 'fast'),
('other_europe', 'Other European Countries', 'Europe', TRUE, '["TOEFL", "IELTS", "PTE"]', TRUE, 'medium'),
('other', 'Other Countries', 'Global', TRUE, '["TOEFL", "IELTS", "PTE", "Duolingo"]', TRUE, 'medium');

-- ============================================================================
-- TEST PROS AND CONS
-- ============================================================================

-- TOEFL Pros and Cons
INSERT INTO test_pros_cons (test_id, type, description, category, priority) VALUES
((SELECT id FROM tests WHERE name = 'TOEFL'), 'pro', 'Accepted by 100% of universities worldwide', 'recognition', 1),
((SELECT id FROM tests WHERE name = 'TOEFL'), 'pro', 'Preferred by top US universities including Ivy League', 'recognition', 2),
((SELECT id FROM tests WHERE name = 'TOEFL'), 'pro', 'Available both at home and at test centers', 'convenience', 3),
((SELECT id FROM tests WHERE name = 'TOEFL'), 'pro', 'Strong partnership with ETS for discounts and preparation', 'cost', 4),
((SELECT id FROM tests WHERE name = 'TOEFL'), 'pro', 'Academic English focus perfect for university applications', 'content', 5),
((SELECT id FROM tests WHERE name = 'TOEFL'), 'con', 'More expensive than some alternatives ($185)', 'cost', 1),
((SELECT id FROM tests WHERE name = 'TOEFL'), 'con', 'Results take 4-8 days (not instant)', 'convenience', 2),
((SELECT id FROM tests WHERE name = 'TOEFL'), 'con', 'Challenging for non-academic English backgrounds', 'difficulty', 3);

-- IELTS Pros and Cons  
INSERT INTO test_pros_cons (test_id, type, description, category, priority) VALUES
((SELECT id FROM tests WHERE name = 'IELTS'), 'pro', 'Required by UK, Australian, and Canadian immigration', 'recognition', 1),
((SELECT id FROM tests WHERE name = 'IELTS'), 'pro', 'Offers both Academic and General Training versions', 'flexibility', 2),
((SELECT id FROM tests WHERE name = 'IELTS'), 'pro', 'Face-to-face speaking test feels more natural', 'format', 3),
((SELECT id FROM tests WHERE name = 'IELTS'), 'pro', 'Widely recognized in Commonwealth countries', 'recognition', 4),
((SELECT id FROM tests WHERE name = 'IELTS'), 'con', 'Most expensive test option ($215)', 'cost', 1),
((SELECT id FROM tests WHERE name = 'IELTS'), 'con', 'Only available at test centers (no home testing)', 'convenience', 2),
((SELECT id FROM tests WHERE name = 'IELTS'), 'con', 'Longer test duration (2 hours 45 minutes)', 'convenience', 3),
((SELECT id FROM tests WHERE name = 'IELTS'), 'con', 'Results take 3-5 days', 'convenience', 4);

-- IELTS UKVI Pros and Cons
INSERT INTO test_pros_cons (test_id, type, description, category, priority) VALUES
((SELECT id FROM tests WHERE name = 'IELTS UKVI'), 'pro', 'Required for UK visa and immigration applications', 'recognition', 1),
((SELECT id FROM tests WHERE name = 'IELTS UKVI'), 'pro', '100% acceptance rate for UK applications', 'recognition', 2),
((SELECT id FROM tests WHERE name = 'IELTS UKVI'), 'pro', 'Same test format as regular IELTS', 'familiarity', 3),
((SELECT id FROM tests WHERE name = 'IELTS UKVI'), 'con', 'Most expensive option ($230)', 'cost', 1),
((SELECT id FROM tests WHERE name = 'IELTS UKVI'), 'con', 'Limited test center availability', 'convenience', 2),
((SELECT id FROM tests WHERE name = 'IELTS UKVI'), 'con', 'Only useful for UK applications', 'flexibility', 3),
((SELECT id FROM tests WHERE name = 'IELTS UKVI'), 'con', 'Strict ID and security requirements', 'convenience', 4);

-- PTE Academic Pros and Cons
INSERT INTO test_pros_cons (test_id, type, description, category, priority) VALUES
((SELECT id FROM tests WHERE name = 'PTE'), 'pro', 'Fastest results available - 48 hours (2 days) after test', 'convenience', 1),
((SELECT id FROM tests WHERE name = 'PTE'), 'pro', 'AI-based scoring eliminates human bias and scoring inconsistency', 'fairness', 2),
((SELECT id FROM tests WHERE name = 'PTE'), 'pro', 'Available at home (PTE Academic Online) and at test centers', 'convenience', 3),
((SELECT id FROM tests WHERE name = 'PTE'), 'pro', 'Continuous 2-hour session with no breaks - get it done faster', 'convenience', 4),
((SELECT id FROM tests WHERE name = 'PTE'), 'pro', 'Highest acceptance in Australia (100%) and strong in Canada (90%)', 'recognition', 5),
((SELECT id FROM tests WHERE name = 'PTE'), 'pro', 'Integrated tasks test real-world English skills', 'content', 6),
((SELECT id FROM tests WHERE name = 'PTE'), 'con', 'Lower US acceptance (75%) compared to TOEFL or IELTS', 'recognition', 1),
((SELECT id FROM tests WHERE name = 'PTE'), 'con', 'AI-recorded speaking may feel impersonal (no human examiner)', 'format', 2),
((SELECT id FROM tests WHERE name = 'PTE'), 'con', 'Continuous session with no breaks can be mentally exhausting', 'difficulty', 3),
((SELECT id FROM tests WHERE name = 'PTE'), 'con', 'Requires strong computer typing skills for writing section', 'difficulty', 4);

-- PTE UKVI Pros and Cons
INSERT INTO test_pros_cons (test_id, type, description, category, priority) VALUES
((SELECT id FROM tests WHERE name = 'PTE UKVI'), 'pro', 'Required for UK visa and immigration applications (100% acceptance)', 'recognition', 1),
((SELECT id FROM tests WHERE name = 'PTE UKVI'), 'pro', 'Same fast 48-hour results as PTE Academic', 'convenience', 2),
((SELECT id FROM tests WHERE name = 'PTE UKVI'), 'pro', 'Same test format and scoring as PTE Academic', 'familiarity', 3),
((SELECT id FROM tests WHERE name = 'PTE UKVI'), 'pro', 'AI scoring ensures fairness and consistency', 'fairness', 4),
((SELECT id FROM tests WHERE name = 'PTE UKVI'), 'con', 'Must be taken at UKVI-approved centers (not available online)', 'convenience', 1),
((SELECT id FROM tests WHERE name = 'PTE UKVI'), 'con', 'Limited test center availability compared to standard PTE', 'convenience', 2),
((SELECT id FROM tests WHERE name = 'PTE UKVI'), 'con', 'Only useful for UK visa applications', 'flexibility', 3),
((SELECT id FROM tests WHERE name = 'PTE UKVI'), 'con', 'Same cost as PTE Academic despite limited use case', 'cost', 4);

-- PTE Home Pros and Cons
INSERT INTO test_pros_cons (test_id, type, description, category, priority) VALUES
((SELECT id FROM tests WHERE name = 'PTE Home'), 'pro', 'Fully online from home - no need to travel to test center', 'convenience', 1),
((SELECT id FROM tests WHERE name = 'PTE Home'), 'pro', 'Lower cost ($183) than Academic variants', 'cost', 2),
((SELECT id FROM tests WHERE name = 'PTE Home'), 'pro', 'Fast 48-hour results', 'convenience', 3),
((SELECT id FROM tests WHERE name = 'PTE Home'), 'pro', 'Shorter test duration (90 minutes)', 'convenience', 4),
((SELECT id FROM tests WHERE name = 'PTE Home'), 'pro', '100% acceptance for UK Home Office visa routes', 'recognition', 5),
((SELECT id FROM tests WHERE name = 'PTE Home'), 'con', 'Only accepted for UK Home Office visa routes (very limited use)', 'flexibility', 1),
((SELECT id FROM tests WHERE name = 'PTE Home'), 'con', 'Strict remote proctoring rules (camera, room checks)', 'convenience', 2),
((SELECT id FROM tests WHERE name = 'PTE Home'), 'con', 'Not accepted for academic study purposes', 'recognition', 3),
((SELECT id FROM tests WHERE name = 'PTE Home'), 'con', 'Technical requirements can be challenging', 'difficulty', 4);

-- Duolingo English Test Pros and Cons
INSERT INTO test_pros_cons (test_id, type, description, category, priority) VALUES
((SELECT id FROM tests WHERE name = 'Duolingo'), 'pro', 'Most affordable option at $65 (bundle pricing available)', 'cost', 1),
((SELECT id FROM tests WHERE name = 'Duolingo'), 'pro', 'Fastest test completion - only 60 minutes (1 hour)', 'convenience', 2),
((SELECT id FROM tests WHERE name = 'Duolingo'), 'pro', 'Results within 48 hours (option for 12-hour results with fee)', 'convenience', 3),
((SELECT id FROM tests WHERE name = 'Duolingo'), 'pro', 'Fully online from home - available 24/7 on-demand', 'convenience', 4),
((SELECT id FROM tests WHERE name = 'Duolingo'), 'pro', 'Adaptive test algorithm adjusts difficulty to your performance', 'content', 5),
((SELECT id FROM tests WHERE name = 'Duolingo'), 'pro', 'Unlimited score sharing to institutions (up to 40 at once)', 'convenience', 6),
((SELECT id FROM tests WHERE name = 'Duolingo'), 'pro', 'Growing acceptance at universities worldwide (especially post-COVID)', 'recognition', 7),
((SELECT id FROM tests WHERE name = 'Duolingo'), 'con', 'Not accepted by all universities yet (lower acceptance than TOEFL/IELTS)', 'recognition', 1),
((SELECT id FROM tests WHERE name = 'Duolingo'), 'con', 'Maximum 3 attempts in a 30-day window (limited retakes)', 'flexibility', 2),
((SELECT id FROM tests WHERE name = 'Duolingo'), 'con', 'Requires specific technical setup (single display, webcam, quiet environment)', 'difficulty', 3),
((SELECT id FROM tests WHERE name = 'Duolingo'), 'con', 'Video interview/writing sample is unscored but sent to institutions', 'format', 4),
((SELECT id FROM tests WHERE name = 'Duolingo'), 'con', '21-day deadline to start test after purchasing credit', 'flexibility', 5);

-- ============================================================================
-- COUNTRY-SPECIFIC TEST INFORMATION
-- ============================================================================

-- USA Test Information
INSERT INTO country_test_info (country_code, test_id, acceptance_rate, processing_priority, minimum_score, recommended_score, is_preferred, special_notes) VALUES
('usa', (SELECT id FROM tests WHERE name = 'TOEFL'), 100.0, 5, 80, 100, TRUE, 'TOEFL is the gold standard for US universities. Preferred by Ivy League and top-tier institutions.'),
('usa', (SELECT id FROM tests WHERE name = 'IELTS'), 95.0, 4, 6.5, 7.0, FALSE, 'Widely accepted alternative to TOEFL. Some universities prefer IELTS for specific programs.'),
('usa', (SELECT id FROM tests WHERE name = 'PTE'), 75.0, 3, 60, 70, FALSE, 'Growing acceptance, especially in graduate programs and newer universities.'),
('usa', (SELECT id FROM tests WHERE name = 'Duolingo'), 60.0, 2, 105, 120, FALSE, 'Accepted by many universities, especially after COVID-19. Good backup option.');

-- UK Test Information
INSERT INTO country_test_info (country_code, test_id, acceptance_rate, processing_priority, minimum_score, recommended_score, is_preferred, special_notes) VALUES
('uk', (SELECT id FROM tests WHERE name = 'IELTS UKVI'), 100.0, 5, 5.5, 6.5, TRUE, 'Required for UK visa applications. Must be taken at approved SELT centers.'),
('uk', (SELECT id FROM tests WHERE name = 'IELTS'), 100.0, 4, 6.0, 7.0, TRUE, 'Standard requirement for UK universities. Academic version required for degree programs.'),
('uk', (SELECT id FROM tests WHERE name = 'PTE UKVI'), 100.0, 5, 43, 59, FALSE, 'Required for UK visa applications. Must be taken at UKVI-approved centers with stricter proctoring. 48-hour results.'),
('uk', (SELECT id FROM tests WHERE name = 'PTE Home'), 100.0, 3, 30, 43, FALSE, 'For UK Home Office family/work visa routes only. Fully online from home. Not for academic study.'),
('uk', (SELECT id FROM tests WHERE name = 'TOEFL'), 85.0, 3, 90, 100, FALSE, 'Accepted by most UK universities but IELTS is strongly preferred.');

-- Canada Test Information
INSERT INTO country_test_info (country_code, test_id, acceptance_rate, processing_priority, minimum_score, recommended_score, is_preferred, special_notes) VALUES
('canada', (SELECT id FROM tests WHERE name = 'TOEFL'), 100.0, 5, 86, 100, TRUE, 'TOEFL has 100% acceptance rate across Canadian universities and immigration.'),
('canada', (SELECT id FROM tests WHERE name = 'IELTS'), 100.0, 5, 6.5, 7.0, TRUE, 'Equally preferred with TOEFL. Required for Canadian immigration programs.'),
('canada', (SELECT id FROM tests WHERE name = 'PTE'), 90.0, 4, 65, 75, FALSE, 'Strong acceptance, especially for immigration purposes.'),
('canada', (SELECT id FROM tests WHERE name = 'Duolingo'), 70.0, 3, 115, 130, FALSE, 'Growing acceptance in Canadian universities.');

-- Australia Test Information
INSERT INTO country_test_info (country_code, test_id, acceptance_rate, processing_priority, minimum_score, recommended_score, is_preferred, special_notes) VALUES
('australia', (SELECT id FROM tests WHERE name = 'IELTS'), 100.0, 5, 6.0, 7.0, TRUE, 'IELTS is the traditional favorite for Australian universities and immigration.'),
('australia', (SELECT id FROM tests WHERE name = 'TOEFL'), 95.0, 4, 79, 94, TRUE, 'TOEFL has 100% university acceptance and growing preference.'),
('australia', (SELECT id FROM tests WHERE name = 'PTE'), 100.0, 5, 58, 65, TRUE, 'PTE Academic is highly preferred in Australia with fast processing.'),
('australia', (SELECT id FROM tests WHERE name = 'Duolingo'), 75.0, 3, 105, 120, FALSE, 'Accepted by many Australian universities, especially post-COVID.');

-- Germany Test Information
INSERT INTO country_test_info (country_code, test_id, acceptance_rate, processing_priority, minimum_score, recommended_score, is_preferred, special_notes) VALUES
('germany', (SELECT id FROM tests WHERE name = 'TOEFL'), 90.0, 4, 80, 95, TRUE, 'TOEFL is widely accepted across German universities, especially for technical programs.'),
('germany', (SELECT id FROM tests WHERE name = 'IELTS'), 85.0, 4, 6.0, 7.0, FALSE, 'Good alternative to TOEFL, accepted by most German institutions.'),
('germany', (SELECT id FROM tests WHERE name = 'PTE'), 70.0, 3, 60, 70, FALSE, 'Growing acceptance in German universities.');

-- Singapore Test Information
INSERT INTO country_test_info (country_code, test_id, acceptance_rate, processing_priority, minimum_score, recommended_score, is_preferred, special_notes) VALUES
('singapore', (SELECT id FROM tests WHERE name = 'TOEFL'), 100.0, 5, 85, 100, TRUE, 'TOEFL is the preferred choice for Singaporean universities and government programs.'),
('singapore', (SELECT id FROM tests WHERE name = 'IELTS'), 95.0, 4, 6.5, 7.0, TRUE, 'Equally accepted with TOEFL across all Singaporean institutions.'),
('singapore', (SELECT id FROM tests WHERE name = 'PTE'), 90.0, 4, 62, 72, FALSE, 'Strong acceptance, especially for graduate programs.'),
('singapore', (SELECT id FROM tests WHERE name = 'Duolingo'), 60.0, 2, 110, 125, FALSE, 'Limited but growing acceptance in Singapore.');

-- ============================================================================
-- PARTNER INTEGRATIONS
-- ============================================================================

-- Galvanize Test Prep Partnership
INSERT INTO partners (name, type, website_url, contact_email, is_active) VALUES
('Galvanize Test Prep', 'test_prep', 'https://galvanizetestprep.com', 'info@galvanizetestprep.com', TRUE);

-- Galvanize Services for TOEFL
INSERT INTO partner_services (partner_id, test_id, service_type, service_name, description, service_url, voucher_code, discount_percentage, call_to_action, display_priority) VALUES
((SELECT id FROM partners WHERE name = 'Galvanize Test Prep'), (SELECT id FROM tests WHERE name = 'TOEFL'), 'preparation_course', 'TOEFL Preparation Course', 'Comprehensive TOEFL preparation with expert instructors and proven strategies', 'https://galvanizetestprep.com/toefl-test/', 'GALVANIZE2025', 20.0, 'Get 20% off TOEFL prep course', 1),
((SELECT id FROM partners WHERE name = 'Galvanize Test Prep'), (SELECT id FROM tests WHERE name = 'TOEFL'), 'voucher_code', 'TOEFL Registration Voucher', 'Official ETS TOEFL registration voucher with discount', 'https://galvanizetestprep.com/toefl-voucher-code/', 'TOEFLDISCOUNT', 15.0, 'Save $25 on TOEFL registration', 2);

-- Galvanize Services for IELTS
INSERT INTO partner_services (partner_id, test_id, service_type, service_name, description, service_url, call_to_action, display_priority) VALUES
((SELECT id FROM partners WHERE name = 'Galvanize Test Prep'), (SELECT id FROM tests WHERE name = 'IELTS'), 'preparation_course', 'IELTS Preparation Course', 'Expert IELTS preparation covering all four skills with British Council certified instructors', 'https://galvanizetestprep.com/ielts/', 'Start IELTS prep course', 1);

-- ============================================================================
-- SAMPLE USER DATA (for testing)
-- ============================================================================

INSERT INTO users (email, name, phone, target_countries, target_universities, test_location, test_location_preference, test_urgency, test_format_preference, quiz_completed_at, is_lead) VALUES
('john.doe@example.com', 'John Doe', '+1-555-0123', '["usa", "canada"]', '["Harvard University", "University of Toronto"]', 'New York', 'center', '2-3 weeks', 'computer', datetime('now'), TRUE),
('jane.smith@example.com', 'Jane Smith', '+44-20-7946-0958', '["uk"]', '["University of Oxford", "Imperial College London"]', 'London', 'center', '>3 weeks', 'no_preference', datetime('now'), TRUE),
('alex.wong@example.com', 'Alex Wong', NULL, '["australia", "singapore"]', '["University of Melbourne", "National University of Singapore"]', 'Sydney', 'either', '<1 week', 'computer', datetime('now'), TRUE);