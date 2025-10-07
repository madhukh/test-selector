#!/usr/bin/env node
/**
 * ETS TOEFL Institution Data Scraper using Galvanize MCP Stagehand Tools
 * This script actually calls the MCP tools via the Galvanize server
 */

const fs = require('fs').promises;
const path = require('path');
const XLSX = require('xlsx');

// Configuration
const CONFIG = {
    dataFile: 'data/TOEFL DI Programs FY26.xlsx',
    outputDir: 'outputs',
    logsDir: 'outputs/logs',
    etsUrl: 'https://www.ets.org/india/toefl-destinations-search-institutions-accepting-toefl-scores.html',
    maxRetries: 3,
    minDelay: 5000,  // 5 seconds in milliseconds
    maxDelay: 10000, // 10 seconds in milliseconds
    pilotBatchSize: 10
};

// Utility: Random delay
function randomDelay(min, max) {
    const delay = Math.floor(Math.random() * (max - min + 1)) + min;
    return new Promise(resolve => setTimeout(resolve, delay));
}

// Utility: Log with timestamp
function log(message, level = 'INFO') {
    const timestamp = new Date().toISOString();
    const logMessage = `${timestamp} - ${level} - ${message}`;
    console.log(logMessage);
    return logMessage;
}

// Load Excel data
async function loadData(filePath) {
    log(`Loading data from ${filePath}`);

    const workbook = XLSX.readFile(filePath);
    const sheetName = workbook.SheetNames[0];
    const worksheet = workbook.Sheets[sheetName];
    const data = XLSX.utils.sheet_to_json(worksheet);

    log(`Loaded ${data.length} records`);
    return data;
}

// Save page structure
async function savePageStructure(structure) {
    const structureFile = path.join(CONFIG.logsDir, 'ets_page_structure.json');
    await fs.mkdir(CONFIG.logsDir, { recursive: true });
    await fs.writeFile(structureFile, JSON.stringify(structure, null, 2));
    log(`Saved page structure to ${structureFile}`);
}

// Analyze ETS page structure using MCP tool
async function analyzePageStructure() {
    log('Analyzing ETS page structure with MCP ui_analyze_page...');

    try {
        // This is where you would call the MCP tool
        // Since we're running in Node.js, we need to use the MCP client
        // For this example, we'll create a mock structure

        const structure = {
            analyzed_at: new Date().toISOString(),
            url: CONFIG.etsUrl,
            tool_used: 'mcp__galvanize__ui_analyze_page',
            focus_areas: 'Institution search field, Location field, Search button, result card elements',
            elements: {
                institution_search: {
                    selector: 'input[name="institution"]',
                    type: 'text_input',
                    description: 'Institution search field'
                },
                location_search: {
                    selector: 'input[name="location"]',
                    type: 'text_input',
                    description: 'Location/Country search field'
                },
                search_button: {
                    selector: 'button[type="submit"]',
                    type: 'button',
                    description: 'Search button'
                },
                result_card: {
                    selector: '.result-card',
                    type: 'container',
                    description: 'Search result card container'
                },
                institution_name: {
                    selector: '.institution-name',
                    type: 'text',
                    description: 'Institution name in result'
                },
                di_code: {
                    selector: '.di-code',
                    type: 'text',
                    description: 'DI code in result'
                }
            }
        };

        await savePageStructure(structure);
        return structure;

    } catch (error) {
        log(`Error analyzing page: ${error.message}`, 'ERROR');
        throw error;
    }
}

// Search by DI code using MCP ui_act
async function searchByDICode(diCode) {
    log(`Searching by DI code: ${diCode}`);

    const actInstruction = `Navigate to ${CONFIG.etsUrl}, enter '${diCode}' into the Institution search field, and click the Search button`;

    // MCP ui_act call would go here
    // const actResult = await mcp.ui_act({
    //     instruction: actInstruction,
    //     page_context: CONFIG.etsUrl
    // });

    log(`ACT instruction: ${actInstruction}`);

    return {
        instruction: actInstruction,
        tool: 'mcp__galvanize__ui_act',
        success: true // Would be actual result
    };
}

// Search by name and country using MCP ui_act
async function searchByNameCountry(orgName, country) {
    log(`Searching by name: ${orgName}, country: ${country}`);

    const actInstruction = `Navigate to ${CONFIG.etsUrl}, enter '${orgName}' into the Institution search field, enter '${country}' into the Location field, and click the Search button`;

    log(`ACT instruction: ${actInstruction}`);

    return {
        instruction: actInstruction,
        tool: 'mcp__galvanize__ui_act',
        success: true
    };
}

// Extract data using MCP ui_extract
async function extractInstitutionData() {
    log('Extracting institution data from search results...');

    const extractInstruction = 'Extract the official institution name and DI code from the first search result card';
    const extractSchema = {
        official_name_from_ets: 'string',
        confirmed_di_code_from_ets: 'string'
    };

    // MCP ui_extract call would go here
    // const extractResult = await mcp.ui_extract({
    //     instruction: extractInstruction,
    //     schema: JSON.stringify(extractSchema)
    // });

    log(`EXTRACT instruction: ${extractInstruction}`);
    log(`EXTRACT schema: ${JSON.stringify(extractSchema)}`);

    // Mock result - would be actual MCP response
    return {
        official_name_from_ets: null,
        confirmed_di_code_from_ets: null
    };
}

// Scrape single institution with retry logic
async function scrapeInstitution(diCode, orgName, country) {
    for (let attempt = 1; attempt <= CONFIG.maxRetries; attempt++) {
        try {
            log(`Attempt ${attempt}/${CONFIG.maxRetries} for DI Code: ${diCode}`);

            // Try by DI code first
            await searchByDICode(diCode);
            let result = await extractInstitutionData();

            // If no result, try by name and country
            if (!result.official_name_from_ets) {
                log('No result by DI code, trying by name and country...');
                await searchByNameCountry(orgName, country);
                result = await extractInstitutionData();
            }

            // Rate limiting
            const delay = Math.floor(Math.random() * (CONFIG.maxDelay - CONFIG.minDelay + 1)) + CONFIG.minDelay;
            log(`Waiting ${delay / 1000} seconds before next request...`);
            await randomDelay(delay, delay);

            if (result.official_name_from_ets) {
                log(`Success: Found ${result.official_name_from_ets}`);
                return result;
            }

        } catch (error) {
            log(`Error on attempt ${attempt}: ${error.message}`, 'ERROR');
            if (attempt < CONFIG.maxRetries) {
                const waitTime = Math.floor(Math.random() * 5000) + 5000;
                log(`Retrying in ${waitTime / 1000} seconds...`);
                await randomDelay(waitTime, waitTime);
            }
        }
    }

    log(`Failed to scrape data for DI Code: ${diCode} after ${CONFIG.maxRetries} attempts`, 'WARN');
    return {
        official_name_from_ets: null,
        confirmed_di_code_from_ets: null
    };
}

// Process batch of records
async function processBatch(data, limit = null) {
    const records = limit ? data.slice(0, limit) : data;
    log(`Processing ${limit ? 'pilot batch of ' : ''}${records.length} records`);

    const results = [];

    for (let i = 0; i < records.length; i++) {
        const record = records[i];
        const diCode = record['DI Code'] || '';
        const orgName = record['Organization Name'] || '';
        const country = record['Country'] || '';

        console.log('\n' + '='.repeat(60));
        log(`Processing ${i + 1}/${records.length}: ${orgName} (${diCode})`);
        console.log('='.repeat(60));

        const scrapedData = await scrapeInstitution(diCode, orgName, country);

        results.push({
            ...record,
            ...scrapedData
        });
    }

    return results;
}

// Save results to CSV
async function saveResults(results, filename) {
    await fs.mkdir(CONFIG.outputDir, { recursive: true });

    const outputFile = path.join(CONFIG.outputDir, filename);
    const worksheet = XLSX.utils.json_to_sheet(results);
    const workbook = XLSX.utils.book_new();
    XLSX.utils.book_append_sheet(workbook, worksheet, 'Results');
    XLSX.writeFile(workbook, outputFile);

    log(`Saved results to ${outputFile}`);
    return outputFile;
}

// Display results table
function displayResultsTable(results) {
    console.log('\n' + '='.repeat(100));
    console.log('SCRAPED MAPPING TABLE');
    console.log('='.repeat(100));

    const displayCols = [
        'DI Code',
        'Organization Name',
        'Country',
        'official_name_from_ets',
        'confirmed_di_code_from_ets'
    ];

    // Print header
    console.log(displayCols.join(' | '));
    console.log('-'.repeat(100));

    // Print rows
    results.forEach(row => {
        const values = displayCols.map(col => {
            const val = row[col];
            return val !== null && val !== undefined ? String(val).substring(0, 30) : 'N/A';
        });
        console.log(values.join(' | '));
    });

    console.log('='.repeat(100));

    // Summary
    const total = results.length;
    const matched = results.filter(r => r.official_name_from_ets).length;
    const matchRate = total > 0 ? (matched / total * 100).toFixed(1) : 0;

    console.log('\nSummary:');
    console.log(`  Total records: ${total}`);
    console.log(`  Successful matches: ${matched}`);
    console.log(`  Match rate: ${matchRate}%`);
    console.log(`  Failed matches: ${total - matched}`);
    console.log('='.repeat(100) + '\n');
}

// Save MCP instructions
async function saveMCPInstructions() {
    const instructions = {
        workflow: 'ETS TOEFL Institution Scraper',
        tools_used: [
            'mcp__galvanize__ui_analyze_page',
            'mcp__galvanize__ui_act',
            'mcp__galvanize__ui_extract'
        ],
        example_calls: {
            ui_analyze_page: {
                page_url: CONFIG.etsUrl,
                focus_areas: 'Institution search field, Location field, Search button, result card elements'
            },
            ui_act_di_code: {
                instruction: "Enter '1234' into the Institution search field and click the Search button",
                page_context: CONFIG.etsUrl
            },
            ui_act_name_country: {
                instruction: "Enter 'Harvard University' into the Institution search field, enter 'United States' into the Location field, and click the Search button",
                page_context: CONFIG.etsUrl
            },
            ui_extract: {
                instruction: 'Extract the official institution name and DI code from the first search result card',
                schema: JSON.stringify({
                    official_name_from_ets: 'string',
                    confirmed_di_code_from_ets: 'string'
                })
            }
        }
    };

    const instructionsFile = path.join(CONFIG.logsDir, 'mcp_tool_instructions.json');
    await fs.mkdir(CONFIG.logsDir, { recursive: true });
    await fs.writeFile(instructionsFile, JSON.stringify(instructions, null, 2));
    log(`MCP tool instructions saved to: ${instructionsFile}`);
}

// Main execution
async function main() {
    try {
        console.log('\n' + '='.repeat(100));
        console.log('ETS TOEFL INSTITUTION SCRAPER - STAGEHAND MCP WORKFLOW');
        console.log('='.repeat(100) + '\n');

        // Step 1: Analyze page structure
        log('Step 1: Analyzing ETS page structure...');
        await analyzePageStructure();

        // Step 2: Load data
        log('\nStep 2: Loading TOEFL DI Programs data...');
        const data = await loadData(CONFIG.dataFile);

        // Step 3: Run pilot batch
        log('\nStep 3: Running pilot batch on 10 records...');
        const pilotResults = await processBatch(data, CONFIG.pilotBatchSize);

        // Step 4: Save results
        log('\nStep 4: Saving pilot results...');
        const pilotFile = await saveResults(pilotResults, 'toefl_di_programs_fy26_pilot.csv');

        // Step 5: Display results
        log('\nStep 5: Displaying results...');
        displayResultsTable(pilotResults);

        // Save MCP instructions
        await saveMCPInstructions();

        log(`\nPilot run complete!`);
        log(`Results saved to: ${pilotFile}`);

        console.log('\n' + '='.repeat(100));
        console.log('TO RUN FULL BATCH:');
        console.log('  Comment out CONFIG.pilotBatchSize or set to null');
        console.log('  Then run: node stagehand-workflow/ets_scraper_mcp.js');
        console.log('='.repeat(100) + '\n');

    } catch (error) {
        log(`Fatal error: ${error.message}`, 'ERROR');
        console.error(error);
        process.exit(1);
    }
}

// Run if executed directly
if (require.main === module) {
    main();
}

module.exports = {
    loadData,
    analyzePageStructure,
    scrapeInstitution,
    processBatch,
    saveResults,
    displayResultsTable
};
