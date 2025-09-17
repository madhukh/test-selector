/**
 * University Search and Autocomplete Utility
 * Handles university data loading, searching, and filtering
 */

class UniversitySearch {
    constructor() {
        this.universities = [];
        this.filteredUniversities = [];
        this.selectedUniversities = new Set();
        this.initialized = false;
    }

    async initialize() {
        if (this.initialized) return;
        
        try {
            const response = await fetch('/data/universities.json');
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            const data = await response.json();
            this.universities = data.universities;
            this.filteredUniversities = [...this.universities];
            this.initialized = true;
            console.log(`Loaded ${this.universities.length} universities`);
        } catch (error) {
            console.error('Error loading universities:', error);
            // Fallback to empty array if loading fails
            this.universities = [];
            this.filteredUniversities = [];
            this.initialized = true;
        }
    }

    /**
     * Search universities by name, city, or country
     * @param {string} query - Search query
     * @param {Object} options - Search options
     * @returns {Array} Filtered universities
     */
    search(query, options = {}) {
        if (!this.initialized) {
            console.warn('UniversitySearch not initialized. Call initialize() first.');
            return [];
        }

        if (!query || query.trim().length < 2) {
            this.filteredUniversities = this.getPopularUniversities(options.countries);
            return this.filteredUniversities.slice(0, options.limit || 10);
        }

        const normalizedQuery = query.toLowerCase().trim();
        
        let filtered = this.universities.filter(university => {
            const nameMatch = university.name.toLowerCase().includes(normalizedQuery);
            const cityMatch = university.city.toLowerCase().includes(normalizedQuery);
            const countryMatch = this.getCountryName(university.country).toLowerCase().includes(normalizedQuery);
            
            return nameMatch || cityMatch || countryMatch;
        });

        // Filter by selected countries if provided
        if (options.countries && options.countries.length > 0) {
            filtered = filtered.filter(university => 
                options.countries.includes(university.country)
            );
        }

        // Sort by relevance (exact name matches first, then popular universities)
        filtered.sort((a, b) => {
            const aNameExact = a.name.toLowerCase().startsWith(normalizedQuery);
            const bNameExact = b.name.toLowerCase().startsWith(normalizedQuery);
            
            if (aNameExact && !bNameExact) return -1;
            if (!aNameExact && bNameExact) return 1;
            
            // Then by popularity
            if (a.popular && !b.popular) return -1;
            if (!a.popular && b.popular) return 1;
            
            // Then by ranking
            return (a.ranking || 999) - (b.ranking || 999);
        });

        this.filteredUniversities = filtered;
        return filtered.slice(0, options.limit || 10);
    }

    /**
     * Get popular universities for given countries
     * @param {Array} countries - Array of country codes
     * @returns {Array} Popular universities
     */
    getPopularUniversities(countries = null) {
        let universities = this.universities.filter(uni => uni.popular);
        
        if (countries && countries.length > 0) {
            universities = universities.filter(uni => countries.includes(uni.country));
        }
        
        return universities.sort((a, b) => (a.ranking || 999) - (b.ranking || 999));
    }

    /**
     * Get universities by country
     * @param {string} countryCode - Country code
     * @returns {Array} Universities in the country
     */
    getUniversitiesByCountry(countryCode) {
        return this.universities
            .filter(uni => uni.country === countryCode)
            .sort((a, b) => (a.ranking || 999) - (b.ranking || 999));
    }

    /**
     * Get university by ID
     * @param {number} id - University ID
     * @returns {Object|null} University object
     */
    getUniversityById(id) {
        return this.universities.find(uni => uni.id === id) || null;
    }

    /**
     * Select a university
     * @param {number} universityId - University ID
     * @returns {boolean} Success status
     */
    selectUniversity(universityId) {
        const university = this.getUniversityById(universityId);
        if (university) {
            this.selectedUniversities.add(universityId);
            return true;
        }
        return false;
    }

    /**
     * Deselect a university
     * @param {number} universityId - University ID
     * @returns {boolean} Success status
     */
    deselectUniversity(universityId) {
        return this.selectedUniversities.delete(universityId);
    }

    /**
     * Get selected universities
     * @returns {Array} Selected university objects
     */
    getSelectedUniversities() {
        return Array.from(this.selectedUniversities)
            .map(id => this.getUniversityById(id))
            .filter(uni => uni !== null);
    }

    /**
     * Clear all selections
     */
    clearSelections() {
        this.selectedUniversities.clear();
    }

    /**
     * Check if university is selected
     * @param {number} universityId - University ID
     * @returns {boolean} Selection status
     */
    isSelected(universityId) {
        return this.selectedUniversities.has(universityId);
    }

    /**
     * Get display name for country code
     * @param {string} countryCode - Country code
     * @returns {string} Country display name
     */
    getCountryName(countryCode) {
        const countryNames = {
            'usa': 'United States',
            'uk': 'United Kingdom',
            'canada': 'Canada',
            'australia': 'Australia',
            'germany': 'Germany',
            'singapore': 'Singapore',
            'other_europe': 'Europe',
            'other': 'Other'
        };
        return countryNames[countryCode] || countryCode;
    }

    /**
     * Format university display text
     * @param {Object} university - University object
     * @returns {string} Formatted display text
     */
    formatUniversityDisplay(university) {
        const countryName = this.getCountryName(university.country);
        return `${university.name} - ${university.city}, ${countryName}`;
    }

    /**
     * Get university statistics
     * @returns {Object} Statistics object
     */
    getStatistics() {
        const stats = {
            total: this.universities.length,
            byCountry: {},
            popular: this.universities.filter(uni => uni.popular).length,
            selected: this.selectedUniversities.size
        };

        this.universities.forEach(uni => {
            const country = this.getCountryName(uni.country);
            stats.byCountry[country] = (stats.byCountry[country] || 0) + 1;
        });

        return stats;
    }
}

// Export for use in other files
if (typeof module !== 'undefined' && module.exports) {
    module.exports = UniversitySearch;
}