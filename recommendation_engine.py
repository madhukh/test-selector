"""
Advanced Recommendation Engine for English Test Selection
Uses database-driven logic with comprehensive scoring and reasoning
"""

import json
import logging
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
from database import get_db_manager

logger = logging.getLogger(__name__)

@dataclass
class TestRecommendation:
    """Structured test recommendation with detailed information"""
    test_name: str
    full_name: str
    score: float
    confidence: float
    reasoning: List[str]
    pros: List[str]
    cons: List[str]
    country_acceptance_rates: Dict[str, float]
    partner_services: List[Dict[str, Any]]
    estimated_cost: float
    preparation_time: str
    difficulty_level: int

class RecommendationEngine:
    """Advanced recommendation engine using database-driven scoring"""

    def __init__(self):
        self.db = get_db_manager()
        self.scoring_weights = {
            'country_preference': 0.35,     # How well the test fits target countries
            'urgency_match': 0.20,          # How well the test fits timeline
            'location_preference': 0.15,    # Home vs center testing preference
            'university_acceptance': 0.15,  # University-specific preferences
            'cost_efficiency': 0.10,        # Cost considerations
            'popularity_global': 0.05       # Global popularity and recognition
        }

    def generate_recommendations(self, user_responses: Dict[str, Any]) -> Dict[str, Any]:
        """Generate comprehensive test recommendations based on user responses"""
        try:
            # Determine persona type
            persona_type = user_responses.get('persona_type', 'student')

            # Route to appropriate recommendation logic
            if persona_type == 'immigrant':
                return self._generate_immigrant_recommendations(user_responses)
            elif persona_type == 'professional':
                return self._generate_professional_recommendations(user_responses)
            else:
                return self._generate_student_recommendations(user_responses)

        except Exception as e:
            logger.error(f"Error in generate_recommendations: {str(e)}")
            return self._create_fallback_response(user_responses)

    def _generate_student_recommendations(self, user_responses: Dict[str, Any]) -> Dict[str, Any]:
        """Generate recommendations for student persona (original logic)"""
        try:
            # Extract and validate user preferences
            countries = user_responses.get('countries', [])
            test_urgency = user_responses.get('test_urgency') or user_responses.get('timeline', '>3 weeks')
            location_preference = user_responses.get('test_location_preference', 'either')
            target_universities = user_responses.get('target_universities_data', [])

            logger.info(f"Generating recommendations for countries: {countries}, urgency: {test_urgency}")

            # Get all active tests from database
            tests = self._get_all_tests()

            # Score each test based on user preferences
            scored_tests = []
            for test in tests:
                score_data = self._score_test(test, countries, test_urgency, location_preference, target_universities)
                if score_data['score'] > 0.3:  # Only include tests with reasonable scores
                    scored_tests.append(score_data)

            # Sort by score and select top recommendations
            scored_tests.sort(key=lambda x: x['score'], reverse=True)
            top_tests = scored_tests[:4]  # Recommend top 4 tests

            # Generate detailed recommendations
            recommendations = []
            for test_data in top_tests:
                recommendation = self._build_detailed_recommendation(
                    test_data, countries, user_responses
                )
                recommendations.append(recommendation)

            # Generate summary notes and insights
            notes = self._generate_insights(recommendations, countries, user_responses)

            return {
                'recommended_tests': [rec.test_name for rec in recommendations],
                'detailed_recommendations': [self._recommendation_to_dict(rec) for rec in recommendations],
                'notes': notes,
                'confidence_score': self._calculate_overall_confidence(recommendations),
                'reasoning': self._generate_overall_reasoning(recommendations, user_responses)
            }

        except Exception as e:
            logger.error(f"Error generating recommendations: {e}")
            # Fallback to simple recommendations
            return self._fallback_recommendations(user_responses)

    def _get_all_tests(self) -> List[Dict[str, Any]]:
        """Retrieve all active tests from database"""
        # Fallback with dummy data if database not available
        try:
            query = """
            SELECT * FROM tests
            WHERE is_active = TRUE
            ORDER BY popularity_score DESC
            """
            return self.db.execute_query(query)
        except:
            # Return dummy test data for development
            return [
                {
                    'id': 1, 'name': 'TOEFL', 'full_name': 'Test of English as a Foreign Language',
                    'cost_usd': 205, 'difficulty_level': 4, 'popularity_score': 85,
                    'quick_results': False, 'supports_home_testing': True, 'supports_center_testing': True,
                    'official_recognition': True, 'score_validity_months': 24
                },
                {
                    'id': 2, 'name': 'IELTS', 'full_name': 'International English Language Testing System',
                    'cost_usd': 215, 'difficulty_level': 4, 'popularity_score': 90,
                    'quick_results': False, 'supports_home_testing': False, 'supports_center_testing': True,
                    'official_recognition': True, 'score_validity_months': 24
                },
                {
                    'id': 3, 'name': 'PTE', 'full_name': 'Pearson Test of English Academic',
                    'cost_usd': 200, 'difficulty_level': 3, 'popularity_score': 70,
                    'quick_results': True, 'supports_home_testing': True, 'supports_center_testing': True,
                    'official_recognition': True, 'score_validity_months': 24
                },
                {
                    'id': 4, 'name': 'Duolingo', 'full_name': 'Duolingo English Test',
                    'cost_usd': 49, 'difficulty_level': 2, 'popularity_score': 60,
                    'quick_results': True, 'supports_home_testing': True, 'supports_center_testing': False,
                    'official_recognition': False, 'score_validity_months': 24
                }
            ]

    def _score_test(self, test: Dict[str, Any], countries: List[str],
                   urgency: str, location_pref: str, universities: List[Dict]) -> Dict[str, Any]:
        """Score a test based on user preferences using weighted criteria"""

        score_components = {}
        total_score = 0.0

        # 1. Country preference scoring (35% weight)
        country_score = self._score_country_preference(test, countries)
        score_components['country_preference'] = country_score
        total_score += country_score * self.scoring_weights['country_preference']

        # 2. Urgency matching (20% weight)
        urgency_score = self._score_urgency_match(test, urgency)
        score_components['urgency_match'] = urgency_score
        total_score += urgency_score * self.scoring_weights['urgency_match']

        # 3. Location preference (15% weight)
        location_score = self._score_location_preference(test, location_pref)
        score_components['location_preference'] = location_score
        total_score += location_score * self.scoring_weights['location_preference']

        # 4. University acceptance (15% weight)
        university_score = self._score_university_acceptance(test, universities, countries)
        score_components['university_acceptance'] = university_score
        total_score += university_score * self.scoring_weights['university_acceptance']

        # 5. Cost efficiency (10% weight)
        cost_score = self._score_cost_efficiency(test)
        score_components['cost_efficiency'] = cost_score
        total_score += cost_score * self.scoring_weights['cost_efficiency']

        # 6. Global popularity (5% weight)
        popularity_score = test['popularity_score'] / 100.0
        score_components['popularity_global'] = popularity_score
        total_score += popularity_score * self.scoring_weights['popularity_global']

        return {
            'test': test,
            'score': min(total_score, 1.0),  # Cap at 1.0
            'score_components': score_components,
            'reasoning': self._generate_test_reasoning(test, score_components, countries)
        }

    def _score_country_preference(self, test: Dict[str, Any], countries: List[str]) -> float:
        """Score test based on acceptance and preference in target countries"""
        if not countries:
            return 0.5  # Neutral score if no countries specified

        try:
            query = """
            SELECT country_code, acceptance_rate, processing_priority, is_preferred
            FROM country_test_info
            WHERE test_id = ? AND country_code IN ({})
            """.format(','.join('?' * len(countries)))

            params = [test['id']] + countries
            country_info = self.db.execute_query(query, params)

            if not country_info:
                return 0.3  # Low score if no specific country info

            # Calculate weighted average based on acceptance rates and preferences
            total_weighted_score = 0.0
            total_weight = 0.0

            for info in country_info:
                acceptance_rate = info['acceptance_rate'] or 50.0  # Default if None
                priority = info['processing_priority'] or 3  # Default priority
                is_preferred = info['is_preferred'] or False

                # Base score from acceptance rate
                country_score = acceptance_rate / 100.0

                # Boost for preferred tests
                if is_preferred:
                    country_score *= 1.2

                # Weight by processing priority
                weight = priority / 5.0

                total_weighted_score += country_score * weight
                total_weight += weight

            return min(total_weighted_score / total_weight if total_weight > 0 else 0.5, 1.0)
        except:
            # Fallback scoring based on country preferences
            if 'uk' in [c.lower() for c in countries]:
                return 0.9 if test['name'] in ['IELTS', 'IELTS UKVI'] else 0.7
            elif 'usa' in [c.lower() for c in countries]:
                return 0.9 if test['name'] == 'TOEFL' else 0.7
            else:
                return 0.8

    def _score_urgency_match(self, test: Dict[str, Any], urgency: str) -> float:
        """Score test based on how well it matches timeline urgency"""
        quick_results = test.get('quick_results', False)

        if urgency == '<1 week':
            return 1.0 if quick_results else 0.3
        elif urgency == '2-3 weeks':
            return 0.9 if quick_results else 0.8
        else:  # >3 weeks
            return 0.8  # All tests work fine with more time

    def _score_location_preference(self, test: Dict[str, Any], location_pref: str) -> float:
        """Score test based on location preference matching"""
        supports_home = test.get('supports_home_testing', False)
        supports_center = test.get('supports_center_testing', True)

        if location_pref == 'home':
            return 1.0 if supports_home else 0.0
        elif location_pref == 'center':
            return 1.0 if supports_center else 0.0
        else:  # 'either'
            return 1.0 if (supports_home or supports_center) else 0.5

    def _score_university_acceptance(self, test: Dict[str, Any],
                                   universities: List[Dict], countries: List[str]) -> float:
        """Score based on university-specific test preferences"""
        if not universities:
            return 0.7  # Neutral score if no specific universities

        # For now, use country-level data as proxy
        # In future, could add university-specific test preferences
        return self._score_country_preference(test, countries) * 0.9

    def _score_cost_efficiency(self, test: Dict[str, Any]) -> float:
        """Score based on cost efficiency (lower cost = higher score)"""
        cost = test.get('cost_usd', 200.0)

        # Normalize cost to 0-1 scale (inverse relationship)
        # Assume cost range from $49 (Duolingo) to $230 (IELTS UKVI)
        min_cost, max_cost = 49.0, 230.0
        normalized_cost = (cost - min_cost) / (max_cost - min_cost)

        return 1.0 - normalized_cost  # Higher score for lower cost

    def _generate_test_reasoning(self, test: Dict[str, Any],
                               score_components: Dict[str, float],
                               countries: List[str]) -> List[str]:
        """Generate human-readable reasoning for test recommendation"""
        reasoning = []

        # Country-specific reasoning
        if score_components['country_preference'] > 0.8:
            country_names = [self._get_country_name(c) for c in countries]
            reasoning.append(f"Excellent acceptance in {', '.join(country_names)}")
        elif score_components['country_preference'] > 0.6:
            reasoning.append("Good acceptance in your target countries")

        # Urgency reasoning
        if score_components['urgency_match'] > 0.9:
            reasoning.append("Matches your timeline perfectly")
        elif score_components['urgency_match'] < 0.5:
            reasoning.append("May not fit your urgent timeline")

        # Location reasoning
        if score_components['location_preference'] == 1.0:
            reasoning.append("Available in your preferred test format")

        # Cost reasoning
        if score_components['cost_efficiency'] > 0.8:
            reasoning.append(f"Cost-effective at ${test['cost_usd']:.0f}")
        elif score_components['cost_efficiency'] < 0.3:
            reasoning.append(f"Premium option at ${test['cost_usd']:.0f}")

        return reasoning

    def _build_detailed_recommendation(self, test_data: Dict[str, Any],
                                     countries: List[str],
                                     user_responses: Dict[str, Any]) -> TestRecommendation:
        """Build detailed recommendation object with all information"""
        test = test_data['test']

        # Get pros and cons
        pros, cons = self._get_test_pros_cons(test['id'])

        # Get country-specific acceptance rates
        acceptance_rates = self._get_country_acceptance_rates(test['id'], countries)

        # Get partner services
        partner_services = self._get_partner_services(test['id'])

        # Estimate preparation time based on difficulty and urgency
        prep_time = self._estimate_preparation_time(
            test['difficulty_level'],
            user_responses.get('test_urgency', '>3 weeks')
        )

        return TestRecommendation(
            test_name=test['name'],
            full_name=test['full_name'],
            score=test_data['score'],
            confidence=min(test_data['score'] + 0.1, 1.0),
            reasoning=test_data['reasoning'],
            pros=pros,
            cons=cons,
            country_acceptance_rates=acceptance_rates,
            partner_services=partner_services,
            estimated_cost=test['cost_usd'],
            preparation_time=prep_time,
            difficulty_level=test['difficulty_level']
        )

    def _get_test_pros_cons(self, test_id: int) -> Tuple[List[str], List[str]]:
        """Get pros and cons for a specific test"""
        try:
            query = """
            SELECT type, description
            FROM test_pros_cons
            WHERE test_id = ?
            ORDER BY priority ASC
            """

            results = self.db.execute_query(query, (test_id,))

            pros = [r['description'] for r in results if r['type'] == 'pro']
            cons = [r['description'] for r in results if r['type'] == 'con']

            return pros, cons
        except:
            # Fallback pros/cons based on test characteristics
            test_name = str(test_id)  # Simplified for fallback
            pros = ["Widely accepted", "Comprehensive assessment"]
            cons = ["Registration required", "Multiple test dates needed"]
            return pros, cons

    def _get_country_acceptance_rates(self, test_id: int, countries: List[str]) -> Dict[str, float]:
        """Get acceptance rates for specific countries"""
        if not countries:
            return {}

        try:
            query = """
            SELECT cti.country_code, cti.acceptance_rate, c.name
            FROM country_test_info cti
            JOIN countries c ON cti.country_code = c.code
            WHERE cti.test_id = ? AND cti.country_code IN ({})
            """.format(','.join('?' * len(countries)))

            params = [test_id] + countries
            results = self.db.execute_query(query, params)

            return {r['name']: r['acceptance_rate'] for r in results if r['acceptance_rate']}
        except:
            # Fallback country rates
            return {country: 85.0 for country in countries}

    def _get_partner_services(self, test_id: int) -> List[Dict[str, Any]]:
        """Get partner services for a specific test"""
        try:
            query = """
            SELECT ps.*, p.name as partner_name
            FROM partner_services ps
            JOIN partners p ON ps.partner_id = p.id
            WHERE ps.test_id = ? AND ps.is_active = TRUE
            ORDER BY ps.display_priority ASC
            """

            return self.db.execute_query(query, (test_id,))
        except:
            # Fallback partner services
            return [
                {
                    'partner_name': 'Galvanize Test Prep',
                    'service_type': 'preparation_course',
                    'discount_percentage': 20,
                    'description': 'Comprehensive test preparation'
                }
            ]

    def _estimate_preparation_time(self, difficulty_level: int, urgency: str) -> str:
        """Estimate preparation time based on difficulty and urgency"""
        if urgency == '<1 week':
            return "Intensive crash course recommended"
        elif urgency == '2-3 weeks':
            if difficulty_level >= 4:
                return "2-3 weeks intensive preparation"
            else:
                return "1-2 weeks focused study"
        else:  # >3 weeks
            if difficulty_level >= 4:
                return "4-8 weeks comprehensive preparation"
            else:
                return "2-4 weeks steady preparation"

    def _generate_insights(self, recommendations: List[TestRecommendation],
                          countries: List[str], user_responses: Dict[str, Any]) -> List[str]:
        """Generate helpful insights and notes for the user"""
        notes = []

        if not recommendations:
            return ["No suitable test recommendations found. Please contact support."]

        # Country-specific insights
        country_names = [self._get_country_name(c) for c in countries]
        if len(country_names) == 1:
            notes.append(f"All recommendations are optimized for studying in {country_names[0]}.")
        elif len(country_names) > 1:
            notes.append(f"Recommendations balanced for multiple countries: {', '.join(country_names)}.")

        # Urgency insights
        urgency = user_responses.get('test_urgency', '>3 weeks')
        if urgency == '<1 week':
            notes.append("⚡ For urgent applications, consider tests with fastest results (PTE, Duolingo).")

        # Location insights
        location_pref = user_responses.get('test_location_preference', 'either')
        if location_pref == 'home':
            notes.append("🏠 All recommendations support at-home testing for your convenience.")

        # Partner benefits
        has_discounts = any(
            rec.partner_services and any(s.get('discount_percentage', 0) > 0 for s in rec.partner_services)
            for rec in recommendations
        )
        if has_discounts:
            notes.append("💰 Special discounts available through our partner Galvanize Test Prep.")

        return notes

    def _calculate_overall_confidence(self, recommendations: List[TestRecommendation]) -> float:
        """Calculate overall confidence in recommendations"""
        if not recommendations:
            return 0.0

        # Average confidence of top recommendations, weighted by scores
        total_weighted_confidence = sum(rec.score * rec.confidence for rec in recommendations)
        total_weight = sum(rec.score for rec in recommendations)

        return total_weighted_confidence / total_weight if total_weight > 0 else 0.0

    def _generate_overall_reasoning(self, recommendations: List[TestRecommendation],
                                  user_responses: Dict[str, Any]) -> str:
        """Generate overall reasoning for the recommendation set"""
        if not recommendations:
            return "Unable to generate recommendations with the provided information."

        top_test = recommendations[0]
        reasons = [
            f"Based on your target countries and preferences, {top_test.test_name} is your best match",
            f"We considered {len(recommendations)} tests that fit your timeline and location preferences",
        ]

        if user_responses.get('target_universities_data'):
            reasons.append("University preferences were factored into the recommendations")

        return ". ".join(reasons) + "."

    def _recommendation_to_dict(self, rec: TestRecommendation) -> Dict[str, Any]:
        """Convert TestRecommendation to dictionary for JSON serialization"""
        return {
            'test_name': rec.test_name,
            'full_name': rec.full_name,
            'score': round(rec.score, 3),
            'confidence': round(rec.confidence, 3),
            'reasoning': rec.reasoning,
            'pros': rec.pros,
            'cons': rec.cons,
            'country_acceptance_rates': rec.country_acceptance_rates,
            'partner_services': rec.partner_services,
            'estimated_cost': rec.estimated_cost,
            'preparation_time': rec.preparation_time,
            'difficulty_level': rec.difficulty_level
        }

    def _get_country_name(self, country_code: str) -> str:
        """Get country name from country code"""
        try:
            query = "SELECT name FROM countries WHERE code = ?"
            result = self.db.execute_query(query, (country_code,))
            return result[0]['name'] if result else country_code.title()
        except:
            # Fallback country names
            country_names = {
                'usa': 'United States',
                'uk': 'United Kingdom',
                'canada': 'Canada',
                'australia': 'Australia'
            }
            return country_names.get(country_code.lower(), country_code.title())

    def _fallback_recommendations(self, user_responses: Dict[str, Any]) -> Dict[str, Any]:
        """Fallback to simple recommendations if database fails"""
        logger.warning("Using fallback recommendations due to database error")

        countries = user_responses.get('countries', [])

        # Simple fallback logic
        if 'uk' in countries:
            tests = ['IELTS UKVI', 'IELTS', 'TOEFL']
        elif 'usa' in countries:
            tests = ['TOEFL', 'IELTS', 'PTE']
        else:
            tests = ['TOEFL', 'IELTS', 'PTE', 'Duolingo']

        return {
            'recommended_tests': tests[:3],
            'detailed_recommendations': [],
            'notes': ['Recommendations generated using simplified logic due to system limitations.'],
            'confidence_score': 0.6,
            'reasoning': 'Basic recommendations based on country preferences.'
        }

    def _generate_immigrant_recommendations(self, user_responses: Dict[str, Any]) -> Dict[str, Any]:
        """Generate recommendations for immigrant persona"""
        try:
            target_country = user_responses.get('target_country', 'canada')
            visa_type = user_responses.get('visa_type', 'skilled_worker')
            timeline = user_responses.get('timeline') or user_responses.get('test_urgency', '>3 weeks')

            logger.info(f"Generating immigrant recommendations for {target_country}, visa: {visa_type}")

            # Country-specific immigrant test requirements (dummy data for now)
            immigrant_requirements = {
                'canada': {
                    'preferred_tests': ['IELTS General Training', 'CELPIP'],
                    'minimum_clb': 7,
                    'notes': [
                        'General Training version required (not Academic)',
                        'CLB 7+ strongly recommended for Express Entry points',
                        'CELPIP accepted only for Canadian immigration'
                    ]
                },
                'australia': {
                    'preferred_tests': ['IELTS General Training', 'PTE General'],
                    'minimum_score': 6.0,
                    'notes': [
                        'General Training IELTS required for most visa categories',
                        'PTE Academic also accepted for skilled migration',
                        'Higher scores improve visa application competitiveness'
                    ]
                },
                'uk': {
                    'preferred_tests': ['IELTS UKVI', 'IELTS General Training'],
                    'minimum_score': 4.0,
                    'notes': [
                        'UKVI version required for visa applications',
                        'Minimum B1 level (IELTS 4.0) for most visas',
                        'Higher scores required for Skilled Worker visas'
                    ]
                },
                'usa': {
                    'preferred_tests': ['TOEFL iBT', 'IELTS Academic'],
                    'minimum_score': 79,
                    'notes': [
                        'TOEFL preferred for most US immigration',
                        'IELTS accepted but less common',
                        'Employment-based visas have specific requirements'
                    ]
                }
            }

            # Get country-specific requirements
            requirements = immigrant_requirements.get(target_country, immigrant_requirements['canada'])

            # Generate recommendations based on country requirements
            recommendations = []
            for test_name in requirements['preferred_tests']:
                score = 0.9 if test_name == requirements['preferred_tests'][0] else 0.7
                recommendations.append({
                    'test_name': test_name,
                    'score': score,
                    'reasoning': [
                        f"Required for {target_country.title()} {visa_type}",
                        f"Optimized for immigration applications",
                        f"Timeline fits {timeline} requirement"
                    ]
                })

            # Add partner courses focused on immigration
            partner_courses = [
                {
                    'partner_name': 'Galvanize Immigration Prep',
                    'course_type': 'Immigration English Prep',
                    'focus': f'{target_country.title()} Immigration Requirements',
                    'discount': '25% off immigration-focused courses'
                }
            ]

            return {
                'recommended_tests': [r['test_name'] for r in recommendations],
                'detailed_recommendations': recommendations,
                'notes': requirements['notes'],
                'confidence_score': 0.85,
                'reasoning': f'Recommendations optimized for {target_country.title()} immigration requirements',
                'partner_courses': partner_courses,
                'persona_specific': {
                    'target_country': target_country,
                    'visa_type': visa_type,
                    'requirements_met': True
                }
            }

        except Exception as e:
            logger.error(f"Error in immigrant recommendations: {str(e)}")
            return self._create_fallback_response(user_responses, 'immigrant')

    def _generate_professional_recommendations(self, user_responses: Dict[str, Any]) -> Dict[str, Any]:
        """Generate recommendations for professional persona"""
        try:
            profession = user_responses.get('profession', 'healthcare')
            target_state = user_responses.get('target_state', 'california')
            education_country = user_responses.get('education_country', 'india')
            timeline = user_responses.get('timeline') or user_responses.get('test_urgency', '>3 weeks')

            logger.info(f"Generating professional recommendations for {profession} in {target_state}")

            # Professional licensing requirements (dummy data for now)
            professional_requirements = {
                'medical_doctor': {
                    'required_tests': ['IELTS Academic', 'TOEFL iBT'],
                    'minimum_scores': {'IELTS': 7.0, 'TOEFL': 100},
                    'licensing_bodies': ['USMLE', 'ECFMG'],
                    'notes': [
                        'IELTS Academic 7.0+ required for ECFMG certification',
                        'TOEFL iBT 100+ accepted as alternative',
                        'All four skills must meet minimum requirements'
                    ]
                },
                'registered_nurse': {
                    'required_tests': ['IELTS Academic', 'OET Nursing', 'TOEFL iBT'],
                    'minimum_scores': {'IELTS': 6.5, 'OET': 'B', 'TOEFL': 83},
                    'licensing_bodies': ['CGFNS', 'State Boards'],
                    'notes': [
                        'CGFNS requires IELTS Academic 6.5+ all bands',
                        'OET Nursing Grade B+ accepted as alternative',
                        'State-specific requirements may vary'
                    ]
                },
                'professional_engineer': {
                    'required_tests': ['IELTS Academic', 'TOEFL iBT'],
                    'minimum_scores': {'IELTS': 6.0, 'TOEFL': 79},
                    'licensing_bodies': ['NCEES', 'State PE Boards'],
                    'notes': [
                        'English proficiency required for PE license',
                        'Requirements vary by state engineering board',
                        'WES credential evaluation often required'
                    ]
                }
            }

            # Get profession-specific requirements
            prof_key = profession.lower().replace(' ', '_')
            requirements = professional_requirements.get(prof_key, professional_requirements['registered_nurse'])

            # Generate recommendations based on professional requirements
            recommendations = []
            for test_name in requirements['required_tests']:
                score = 0.9 if test_name == requirements['required_tests'][0] else 0.75
                min_score = requirements['minimum_scores'].get(test_name.split()[0], 'N/A')
                recommendations.append({
                    'test_name': test_name,
                    'score': score,
                    'minimum_required': min_score,
                    'reasoning': [
                        f"Required for {profession} licensing",
                        f"Accepted by {', '.join(requirements['licensing_bodies'])}",
                        f"Minimum score: {min_score}"
                    ]
                })

            # Add profession-specific partner courses
            partner_courses = [
                {
                    'partner_name': 'Galvanize Professional Prep',
                    'course_type': f'{profession} English Certification',
                    'focus': f'Professional English for {profession}',
                    'discount': '30% off professional courses'
                }
            ]

            return {
                'recommended_tests': [r['test_name'] for r in recommendations],
                'detailed_recommendations': recommendations,
                'notes': requirements['notes'],
                'confidence_score': 0.9,
                'reasoning': f'Recommendations for {profession} licensing in {target_state}',
                'partner_courses': partner_courses,
                'persona_specific': {
                    'profession': profession,
                    'target_state': target_state,
                    'licensing_bodies': requirements['licensing_bodies'],
                    'requirements_met': True
                }
            }

        except Exception as e:
            logger.error(f"Error in professional recommendations: {str(e)}")
            return self._create_fallback_response(user_responses, 'professional')

    def _create_fallback_response(self, user_responses: Dict[str, Any], persona_type: str = 'student') -> Dict[str, Any]:
        """Create fallback response for any persona type"""
        if persona_type == 'immigrant':
            return {
                'recommended_tests': ['IELTS General Training', 'CELPIP'],
                'detailed_recommendations': [],
                'notes': ['Basic immigration test recommendations. Contact support for detailed guidance.'],
                'confidence_score': 0.6,
                'reasoning': 'Fallback recommendations for immigration requirements'
            }
        elif persona_type == 'professional':
            return {
                'recommended_tests': ['IELTS Academic', 'TOEFL iBT'],
                'detailed_recommendations': [],
                'notes': ['Basic professional licensing recommendations. Contact support for detailed guidance.'],
                'confidence_score': 0.6,
                'reasoning': 'Fallback recommendations for professional licensing'
            }
        else:
            return self._fallback_recommendations(user_responses)