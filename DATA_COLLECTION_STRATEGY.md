# Data Collection Strategy: English Language Tests

## Executive Summary
This document outlines the strategy for collecting comprehensive data about English language tests, their acceptance criteria, and requirements across different use cases (education, immigration, professional licensing).

---

## 1. English Language Test Data

### 1.1 TOEFL (Test of English as a Foreign Language)

#### Primary Sources:
- **Official ETS Website**: https://www.ets.org/toefl
  - Test formats: iBT, Home Edition, Paper Edition
  - Scoring: 0-120 (30 points per section)
  - Test centers: Global locations
  - Pricing: Varies by country ($185-$300)

#### Data Points to Collect:
```json
{
  "test_name": "TOEFL",
  "versions": [
    {
      "name": "TOEFL iBT",
      "format": "computer",
      "duration": "3 hours",
      "sections": ["Reading", "Listening", "Speaking", "Writing"],
      "availability": "global",
      "test_centers": []
    },
    {
      "name": "TOEFL iBT Home Edition",
      "format": "online_proctored",
      "requirements": ["computer", "camera", "microphone"],
      "availability": "select_countries"
    }
  ],
  "pricing_by_country": {},
  "score_validity": "2 years"
}
```

#### Collection Method:
- Web scraping with BeautifulSoup/Scrapy
- API integration if available
- Scheduled updates: Weekly

### 1.2 IELTS (International English Language Testing System)

#### Primary Sources:
- **British Council**: https://www.britishcouncil.org/exam/ielts
- **IDP IELTS**: https://www.ielts.com/
- **Cambridge Assessment**: https://www.cambridgeenglish.org/

#### Data Points:
- IELTS Academic vs General Training
- IELTS UKVI (UK Visas and Immigration)
- Computer-delivered vs Paper-based
- IELTS Online (limited availability)
- Band scores: 0-9
- Test locations and dates

### 1.3 PTE Academic (Pearson Test of English)

#### Primary Sources:
- **Pearson PTE**: https://www.pearsonpte.com/

#### Data Points:
- PTE Academic
- PTE Academic UKVI
- Score range: 10-90
- Computer-based only
- Results in 48 hours

### 1.4 Duolingo English Test

#### Primary Sources:
- **Duolingo English Test**: https://englishtest.duolingo.com/

#### Data Points:
- Online-only format
- Score range: 10-160
- 1-hour duration
- Results in 48 hours
- Pricing: $59 globally

### 1.5 Cambridge English Exams

#### Primary Sources:
- **Cambridge Assessment English**: https://www.cambridgeenglish.org/

#### Data Points:
- C1 Advanced (CAE)
- C2 Proficiency (CPE)
- B2 First (FCE)

### 1.6 Test Format Change Management

#### Challenge: TOEFL New Pattern (January 2025)
Tests frequently update their formats, scoring systems, and delivery methods. Recent examples:
- TOEFL iBT shortened format (July 2023)
- TOEFL introducing new pattern (January 2025)
- IELTS One Skill Retake option (2023)
- PTE Academic scoring algorithm updates

#### Change Detection Strategy:
```python
class TestChangeMonitor:
    def __init__(self):
        self.sources = {
            'toefl': {
                'rss': 'https://www.ets.org/toefl/news.xml',
                'announcements': 'https://www.ets.org/toefl/test-takers/ibt/about/updates',
                'api_endpoint': 'https://api.ets.org/changes'  # If available
            },
            'ielts': {
                'updates': 'https://www.ielts.org/news',
                'british_council': 'https://www.britishcouncil.org/exam/ielts/updates'
            }
        }
    
    def monitor_changes(self):
        """Daily monitoring for test format changes"""
        changes = []
        for test, sources in self.sources.items():
            for source_type, url in sources.items():
                detected_changes = self.check_source(url)
                if detected_changes:
                    changes.append({
                        'test': test,
                        'changes': detected_changes,
                        'effective_date': self.parse_effective_date(detected_changes),
                        'impact_level': self.assess_impact(detected_changes)
                    })
        return changes
```

#### Version Control System:
```sql
-- Track test format versions
CREATE TABLE test_format_versions (
    id INTEGER PRIMARY KEY,
    test_id INTEGER REFERENCES tests(id),
    version_number VARCHAR(20),
    version_name VARCHAR(100),
    effective_date DATE,
    end_date DATE,
    
    -- Format details
    total_duration_minutes INTEGER,
    sections JSON,  -- {"reading": 54, "listening": 41, "speaking": 17, "writing": 29}
    scoring_changes TEXT,
    
    -- Transition information
    announcement_date DATE,
    transition_period_days INTEGER,
    accepts_old_scores BOOLEAN DEFAULT TRUE,
    score_conversion_table JSON,
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Track changes between versions
CREATE TABLE test_format_changes (
    id INTEGER PRIMARY KEY,
    from_version_id INTEGER REFERENCES test_format_versions(id),
    to_version_id INTEGER REFERENCES test_format_versions(id),
    change_type VARCHAR(50), -- 'major', 'minor', 'scoring_only'
    
    -- Change details
    changes_summary TEXT,
    sections_affected JSON,
    score_compatibility VARCHAR(50), -- 'fully_compatible', 'conversion_needed', 'not_compatible'
    
    -- User impact
    user_notification_required BOOLEAN DEFAULT TRUE,
    prep_material_update_required BOOLEAN DEFAULT TRUE
);
```

#### Handling Transition Periods:
1. **Grace Period Management**
   - Track when old format scores are still accepted
   - Notify users about deadline for old format validity
   - Provide format comparison tools

2. **Score Conversion**
   - Maintain conversion tables between old and new formats
   - API endpoints for score translation
   - Historical score preservation

3. **User Communication**
   ```json
   {
     "notification_type": "test_format_change",
     "test": "TOEFL iBT",
     "change_date": "2025-01-15",
     "impact": "high",
     "message": "TOEFL is introducing a new test format...",
     "actions_required": [
       "Review new format structure",
       "Update preparation materials",
       "Consider test date if applying soon"
     ],
     "resources": [
       "https://www.ets.org/toefl/new-format",
       "Conversion tool: /tools/score-converter"
     ]
   }
   ```

4. **Recommendation Engine Adjustments**
   - Flag users whose target dates fall during transition
   - Suggest alternative tests during uncertain periods
   - Provide format-specific recommendations

---

## 2. University Program Data

### 2.1 QS World University Rankings

#### API Access:
```python
# QS doesn't provide official API, alternative sources:
# - TopUniversities.com (web scraping)
# - GitHub datasets
# - Kaggle datasets
```

#### Data Structure:
```json
{
  "university": "MIT",
  "country": "USA",
  "qs_global_rank": 1,
  "qs_subject_ranks": {
    "engineering": 1,
    "computer_science": 1
  },
  "programs": [
    {
      "degree": "Bachelor",
      "name": "Computer Science",
      "english_requirements": {
        "TOEFL": {"min": 100, "preferred": 110},
        "IELTS": {"min": 7.0, "preferred": 7.5}
      }
    }
  ]
}
```

### 2.2 University Websites

#### Automated Collection Strategy:
1. **Build URL database** from university listings
2. **Create scrapers** for common CMS patterns
3. **Use NLP** to extract requirements from admission pages
4. **Manual verification** for top 100 universities

#### Priority Universities by Region:
- **USA**: Ivy League, Top 50 by US News
- **UK**: Russell Group universities
- **Canada**: U15 Group of Canadian Research Universities
- **Australia**: Group of Eight
- **Europe**: Top universities per country

---

## 3. Visa/Immigration Requirements

### 3.1 Government Immigration Websites

#### United States
- **USCIS**: https://www.uscis.gov/
- **State Department**: https://travel.state.gov/
- Visa types: F-1, J-1, H-1B, Green Card
- English requirements vary by visa type

#### United Kingdom
- **UK Visas and Immigration**: https://www.gov.uk/government/organisations/uk-visas-and-immigration
- Visa types: Tier 4, Skilled Worker, Family
- IELTS UKVI specific requirements

#### Canada
- **IRCC**: https://www.canada.ca/en/immigration-refugees-citizenship.html
- Express Entry system
- Language requirements: CLB levels

#### Australia
- **Department of Home Affairs**: https://immi.homeaffairs.gov.au/
- Skilled migration program
- English requirements by visa subclass

#### Ireland
- **INIS** (Irish Naturalisation and Immigration Service): https://www.irishimmigration.ie/
- Critical Skills Employment Permit
- English-speaking country but tests required for some visas
- Stamp 1, 2, 4 visa categories

#### Germany
- **BAMF** (Federal Office for Migration and Refugees): https://www.bamf.de/
- EU Blue Card requirements
- Job Seeker visa
- German language often preferred but English accepted for skilled workers

#### Singapore
- **MOM** (Ministry of Manpower): https://www.mom.gov.sg/
- Employment Pass (EP)
- S Pass requirements
- Tech.Pass for tech professionals
- English as working language

#### Japan
- **ISA** (Immigration Services Agency): https://www.moj.go.jp/isa/
- Highly Skilled Professional visa
- Engineer/Specialist in Humanities visa
- Japanese language preferred but English tests for international companies

#### India
- **Bureau of Immigration**: https://boi.gov.in/
- Employment visa
- Business visa
- Note: India as source country for test-takers, not destination

#### Southeast Asia

##### Thailand
- **Immigration Bureau**: https://www.immigration.go.th/
- Non-Immigrant B visa (Business/Work)
- Smart Visa program

##### Malaysia
- **Immigration Department**: https://www.imi.gov.my/
- Employment Pass
- Malaysia My Second Home (MM2H)

##### Indonesia
- **Directorate General of Immigration**: https://www.imigrasi.go.id/
- KITAS (Limited Stay Permit)
- Work permits

##### Philippines
- **Bureau of Immigration**: https://immigration.gov.ph/
- 9(g) Pre-arranged Employment Visa
- Special visas for BPO workers

##### Vietnam
- **Vietnam Immigration**: https://evisa.xuatnhapcanh.gov.vn/
- Work permit requirements
- Business visa categories

#### Israel
- **Population and Immigration Authority**: https://www.gov.il/en/departments/population_and_immigration_authority
- B/1 Work visa
- A/1 Temporary residence visa
- High-tech worker visas

#### Middle East - Gulf Countries

##### United Arab Emirates
- **ICP** (Federal Authority for Identity & Citizenship): https://www.icp.gov.ae/
- **GDRFA Dubai**: https://gdrfad.gov.ae/
- Golden Visa program
- Green Visa (skilled workers)
- Employment visa categories
- International university campuses (NYU Abu Dhabi, Sorbonne Abu Dhabi)

##### Qatar
- **Ministry of Interior**: https://portal.moi.gov.qa/
- Work Residence Permit
- Education City requirements (multiple US universities)
- World Cup legacy programs

##### Saudi Arabia
- **Ministry of Foreign Affairs**: https://www.mofa.gov.sa/
- Premium Residency
- NEOM project visas
- Vision 2030 skilled worker programs

##### Kuwait
- **Ministry of Interior**: https://www.moi.gov.kw/
- Article 17 & 18 work permits
- Private sector visa requirements

##### Bahrain
- **NPRA** (Nationality, Passports & Residence Affairs): https://www.npra.gov.bh/
- Flexi Permit
- Golden Residency visa

##### Oman
- **Royal Oman Police**: https://www.rop.gov.om/
- Employment visa
- Investor Residency program

### 3.2 International University Campuses

#### Middle East Education Hubs
- **Education City, Qatar**: Carnegie Mellon, Northwestern, Georgetown, Cornell (Weill)
- **NYUAD** (NYU Abu Dhabi): Full degree programs
- **Sorbonne Abu Dhabi**: French system with English programs
- **KAUST** (Saudi Arabia): King Abdullah University of Science & Technology
- **AUS** (American University of Sharjah): US-style education

#### Asia-Pacific Education Hubs
- **NYU Shanghai**: Joint venture with East China Normal University
- **Duke-NUS** (Singapore): Medical school partnership
- **Yale-NUS** (Singapore): Liberal arts college
- **INSEAD Singapore**: Business school campus
- **Monash Malaysia**: Australian university branch

### 3.3 Data Collection Template

```json
{
  "country": "UK",
  "visa_type": "Skilled Worker",
  "description": "Work visa for skilled professionals",
  "english_requirements": {
    "accepted_tests": ["IELTS UKVI", "TOEFL iBT", "PTE Academic UKVI"],
    "minimum_scores": {
      "IELTS UKVI": {
        "overall": 4.0,
        "each_component": 4.0
      },
      "TOEFL iBT": {
        "total": 72,
        "speaking": 16,
        "listening": 16,
        "reading": 18,
        "writing": 17
      }
    },
    "exemptions": ["Native English speakers", "Degree taught in English"]
  }
}
```

---

## 4. Professional/Occupation Requirements

### 4.1 Healthcare Professions

#### Sources:
- **ECFMG** (US medical licensing): https://www.ecfmg.org/
- **GMC** (UK medical council): https://www.gmc-uk.org/
- **NMC** (UK nursing council): https://www.nmc.org.uk/
- **AHPRA** (Australian health practitioners): https://www.ahpra.gov.au/

#### Data Points:
- Profession-specific English requirements
- Accepted test types
- Minimum scores
- Validity periods

### 4.2 Engineering Professions

#### Sources:
- **NCEES** (US engineering): https://ncees.org/
- **Engineers Canada**: https://engineerscanada.ca/
- **Engineering Council UK**: https://www.engc.org.uk/

### 4.3 Teaching Professions

#### Sources:
- State-specific requirements (US)
- Provincial requirements (Canada)
- Teaching councils (UK, Australia)

### 4.4 Finance & Accounting Professions

#### Sources:
- **AICPA** (US CPA certification): https://www.aicpa.org/
- **ACCA** (Global accounting body): https://www.accaglobal.com/
- **CFA Institute**: https://www.cfainstitute.org/
- **CIMA** (Management accounting): https://www.cimaglobal.com/
- **CPA Canada**: https://www.cpacanada.ca/
- **ICAEW** (UK chartered accountants): https://www.icaew.com/

### 4.5 Legal Professions

#### Sources:
- **State Bar Associations** (US): Individual state requirements
- **SRA** (Solicitors Regulation Authority UK): https://www.sra.org.uk/
- **Law Society of Canada**: Provincial law societies
- **Legal Profession Admission Board** (Australia): State-based

### 4.6 Information Technology & Cybersecurity

#### Sources:
- **CompTIA** (Global IT certifications): https://www.comptia.org/
- **Cisco Certifications**: https://www.cisco.com/
- **Microsoft Certifications**: https://learn.microsoft.com/
- **AWS Certifications**: https://aws.amazon.com/certification/
- **ISC2** (CISSP certification): https://www.isc2.org/

### 4.7 Aviation Professions

#### Sources:
- **FAA** (US aviation): https://www.faa.gov/
- **EASA** (European aviation): https://www.easa.europa.eu/
- **ICAO** (International standards): https://www.icao.int/
- **CAA** (UK Civil Aviation Authority): https://www.caa.co.uk/

#### Specific Roles:
- Commercial Pilots
- Air Traffic Controllers
- Aircraft Maintenance Engineers

### 4.8 Social Work & Psychology

#### Sources:
- **ASWB** (US social work boards): https://www.aswb.org/
- **BASW** (British Association of Social Workers): https://www.basw.co.uk/
- **APA** (American Psychological Association): https://www.apa.org/
- **BPS** (British Psychological Society): https://www.bps.org.uk/

### 4.9 Real Estate & Property Management

#### Sources:
- **NAR** (National Association of Realtors US): https://www.nar.realtor/
- **RICS** (Royal Institution of Chartered Surveyors): https://www.rics.org/
- **Real Estate Councils** (State/Province specific)

### 4.10 Tourism & Hospitality Management

#### Sources:
- **AHLA** (American Hotel & Lodging Association): https://www.ahla.com/
- **Institute of Hospitality**: https://www.instituteofhospitality.org/
- **WTTC** (World Travel & Tourism Council): https://wttc.org/

### 4.11 Maritime Professions

#### Sources:
- **IMO** (International Maritime Organization): https://www.imo.org/
- **USCG** (US Coast Guard): https://www.uscg.mil/
- **MCA** (UK Maritime and Coastguard Agency): https://www.gov.uk/government/organisations/maritime-and-coastguard-agency

### 4.12 Data Structure

```json
{
  "profession": "Registered Nurse",
  "country": "UK",
  "regulatory_body": "NMC",
  "english_requirements": {
    "accepted_tests": ["IELTS", "OET"],
    "minimum_scores": {
      "IELTS": {
        "overall": 7.0,
        "each_component": 7.0
      },
      "OET": {
        "grade": "B",
        "each_component": "B"
      }
    }
  }
}
```

---

## 5. Implementation Architecture

### 5.1 Data Collection Pipeline

```python
# Scraper Architecture
class DataCollector:
    def __init__(self):
        self.scrapers = {
            'toefl': TOEFLScraper(),
            'ielts': IELTSScraper(),
            'universities': UniversityScraper(),
            'visas': VisaScraper(),
            'professions': ProfessionScraper()
        }
    
    def collect_all(self):
        for scraper in self.scrapers.values():
            data = scraper.collect()
            self.validate(data)
            self.store(data)
```

### 5.2 Data Validation

```python
# Validation Schema
from pydantic import BaseModel, validator

class TestRequirement(BaseModel):
    test_name: str
    minimum_score: float
    validity_years: int = 2
    
    @validator('test_name')
    def validate_test_name(cls, v):
        valid_tests = ['TOEFL', 'IELTS', 'PTE', 'Duolingo']
        if v not in valid_tests:
            raise ValueError(f'Invalid test: {v}')
        return v
```

### 5.3 Update Schedule

| Data Type | Update Frequency | Method |
|-----------|-----------------|---------|
| Test availability | Daily | API/Scraping |
| Test pricing | Weekly | Scraping |
| University requirements | Monthly | Scraping + Manual |
| Visa requirements | Monthly | Scraping + Monitoring |
| Professional requirements | Quarterly | Manual + Scraping |

---

## 6. Data Storage Schema

### 6.1 Enhanced Database Tables

```sql
-- Test versions with detailed information
CREATE TABLE test_versions (
    id INTEGER PRIMARY KEY,
    test_id INTEGER REFERENCES tests(id),
    version_name VARCHAR(100),
    format VARCHAR(50),
    availability_type VARCHAR(50),
    technical_requirements TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Country-specific test pricing
CREATE TABLE test_pricing (
    id INTEGER PRIMARY KEY,
    test_version_id INTEGER REFERENCES test_versions(id),
    country_code VARCHAR(10),
    currency VARCHAR(10),
    price DECIMAL(10,2),
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(test_version_id, country_code)
);

-- Test center locations
CREATE TABLE test_centers (
    id INTEGER PRIMARY KEY,
    test_id INTEGER REFERENCES tests(id),
    country_code VARCHAR(10),
    city VARCHAR(100),
    address TEXT,
    coordinates POINT,
    active BOOLEAN DEFAULT TRUE
);
```

---

## 7. API Integration Points

### 7.1 Potential API Partners

1. **Test Providers**
   - ETS (TOEFL) - Partner API program
   - British Council (IELTS) - Limited API
   - Pearson (PTE) - Developer portal

2. **Education Data**
   - Common App API (US universities)
   - UCAS (UK universities)
   - StudyPortals API

3. **Immigration Data**
   - No official APIs; web scraping required
   - Change monitoring services recommended

---

## 8. Ethical Considerations

### 8.1 Web Scraping Guidelines

1. **Respect robots.txt**
2. **Implement rate limiting** (1 request per second)
3. **Use caching** to minimize requests
4. **Identify scraper** with proper User-Agent
5. **Monitor for changes** in website structure

### 8.2 Data Privacy

1. **No personal data collection**
2. **Aggregate data only**
3. **Compliance with GDPR/CCPA**
4. **Clear data source attribution**

---

## 9. Quality Assurance

### 9.1 Data Validation Rules

- **Completeness**: All required fields present
- **Accuracy**: Cross-reference multiple sources
- **Timeliness**: Data not older than update schedule
- **Consistency**: Format standardization

### 9.2 Manual Review Process

1. **Sample 5%** of automated data collection
2. **100% review** for critical data (top universities)
3. **User feedback integration** for corrections
4. **Regular audits** of data quality metrics

---

## 10. Monitoring and Maintenance

### 10.1 Monitoring Dashboard

```python
# Key metrics to track
metrics = {
    'data_freshness': 'Days since last update',
    'coverage': 'Percentage of entities with data',
    'accuracy': 'Validation pass rate',
    'scraper_health': 'Success rate of data collection'
}
```

### 10.2 Alert System

- **Critical**: Scraper failures > 24 hours
- **Warning**: Data staleness > 7 days
- **Info**: New data sources available

---

## 11. Cost Estimation

### 11.1 Infrastructure Costs

| Component | Monthly Cost | Notes |
|-----------|-------------|-------|
| Cloud hosting | $200 | AWS/GCP for scrapers |
| Database | $100 | PostgreSQL with backups |
| Proxy services | $150 | For reliable scraping |
| Monitoring | $50 | DataDog/NewRelic |
| **Total** | **$500** | Scalable architecture |

### 11.2 Development Time

| Phase | Hours | Priority |
|-------|-------|----------|
| Scraper development | 120 | High |
| Data validation | 40 | High |
| Database setup | 20 | High |
| API integration | 60 | Medium |
| Monitoring setup | 20 | Medium |
| **Total** | **260 hours** | ~6-7 weeks |

---

## 12. Next Steps

1. **Week 1**: Set up scraping infrastructure
2. **Week 2**: Develop test data scrapers
3. **Week 3**: University data collection
4. **Week 4**: Visa requirements gathering
5. **Week 5**: Professional requirements
6. **Week 6**: Integration and testing
7. **Week 7**: Production deployment

---

## Appendix: Sample Scraper Code

```python
import asyncio
import aiohttp
from bs4 import BeautifulSoup
from typing import Dict, List

class TOEFLScraper:
    BASE_URL = "https://www.ets.org/toefl"
    
    async def get_test_centers(self, country: str) -> List[Dict]:
        """Scrape TOEFL test centers for a country"""
        async with aiohttp.ClientSession() as session:
            url = f"{self.BASE_URL}/test-centers/{country}"
            async with session.get(url) as response:
                html = await response.text()
                soup = BeautifulSoup(html, 'html.parser')
                
                centers = []
                for center in soup.find_all('div', class_='test-center'):
                    centers.append({
                        'name': center.find('h3').text,
                        'address': center.find('address').text,
                        'city': center.get('data-city'),
                        'available_dates': self.parse_dates(center)
                    })
                return centers
    
    def parse_dates(self, center_element):
        """Extract available test dates"""
        # Implementation details
        pass

# Usage
scraper = TOEFLScraper()
centers = await scraper.get_test_centers('USA')
```