<?php
/**
 * Plugin Name: TestSelector Quiz
 * Plugin URI: https://testselector.com
 * Description: Interactive quiz for English test recommendations with Zoho Forms integration
 * Version: 1.0.0
 * Author: TestSelector Team
 * License: GPL v2 or later
 */

// Prevent direct access
if (!defined('ABSPATH')) {
    exit;
}

// Define plugin constants
define('TESTSELECTOR_VERSION', '1.0.0');
define('TESTSELECTOR_PLUGIN_DIR', plugin_dir_path(__FILE__));
define('TESTSELECTOR_PLUGIN_URL', plugin_dir_url(__FILE__));
define('TESTSELECTOR_API_URL', 'http://18.136.193.4'); // Your EC2 instance

// Enqueue scripts and styles
function testselector_enqueue_scripts() {
    if (is_page() || is_single()) {
        wp_enqueue_script(
            'testselector-quiz',
            TESTSELECTOR_PLUGIN_URL . 'assets/js/quiz.js',
            array('jquery'),
            TESTSELECTOR_VERSION,
            true
        );
        
        wp_enqueue_style(
            'testselector-quiz',
            TESTSELECTOR_PLUGIN_URL . 'assets/css/quiz.css',
            array(),
            TESTSELECTOR_VERSION
        );
        
        // Pass API URL to JavaScript
        wp_localize_script('testselector-quiz', 'testselector_ajax', array(
            'api_url' => TESTSELECTOR_API_URL,
            'ajax_url' => admin_url('admin-ajax.php'),
            'nonce' => wp_create_nonce('testselector_nonce')
        ));
    }
}
add_action('wp_enqueue_scripts', 'testselector_enqueue_scripts');

// Register the quiz shortcode
function testselector_quiz_shortcode($atts) {
    $atts = shortcode_atts(array(
        'zoho_form_id' => '', // Zoho form ID to be configured
        'style' => 'default'
    ), $atts);
    
    ob_start();
    ?>
    <div id="testselector-quiz-container" class="testselector-quiz <?php echo esc_attr($atts['style']); ?>">
        <!-- Loading State -->
        <div class="quiz-loading">
            <div class="spinner"></div>
            <p>Loading your personalized quiz...</p>
        </div>
        
        <!-- Quiz Content (populated by JavaScript) -->
        <div id="quiz-content" style="display:none;">
            <!-- Progress Bar -->
            <div class="quiz-progress">
                <div class="progress-bar">
                    <div class="progress-fill" style="width: 0%;"></div>
                </div>
                <span class="progress-text">Question 1 of 7</span>
            </div>
            
            <!-- Question Container -->
            <div class="question-container">
                <h2 class="question-text"></h2>
                <div class="options-container"></div>
            </div>
            
            <!-- Navigation -->
            <div class="quiz-navigation">
                <button id="prev-btn" class="quiz-btn secondary" style="display:none;">Previous</button>
                <button id="next-btn" class="quiz-btn primary" disabled>Next</button>
            </div>
        </div>
        
        <!-- Lead Capture Modal (Zoho Form) -->
        <div id="lead-capture-modal" class="modal" style="display:none;">
            <div class="modal-content">
                <h2>You're one step away from your personalized recommendations!</h2>
                <p>Enter your details to see which English test is perfect for you</p>
                
                <!-- Zoho Form will be embedded here -->
                <div id="zoho-form-container" data-form-id="<?php echo esc_attr($atts['zoho_form_id']); ?>">
                    <!-- Zoho form iframe will be inserted via JavaScript -->
                </div>
            </div>
        </div>
        
        <!-- Results Container -->
        <div id="results-container" style="display:none;">
            <h2>Your Personalized Test Recommendations</h2>
            <div class="recommendations-list"></div>
            
            <!-- Galvanize Courses Section -->
            <div class="partner-courses">
                <h3>Recommended Preparation Courses</h3>
                <div class="courses-grid"></div>
            </div>
        </div>
    </div>
    <?php
    return ob_get_clean();
}
add_shortcode('testselector_quiz', 'testselector_quiz_shortcode');

// Admin menu for plugin settings
function testselector_admin_menu() {
    add_menu_page(
        'TestSelector Quiz Settings',
        'TestSelector Quiz',
        'manage_options',
        'testselector-quiz',
        'testselector_settings_page',
        'dashicons-forms',
        30
    );
}
add_action('admin_menu', 'testselector_admin_menu');

// Settings page
function testselector_settings_page() {
    ?>
    <div class="wrap">
        <h1>TestSelector Quiz Settings</h1>
        <form method="post" action="options.php">
            <?php settings_fields('testselector_settings'); ?>
            <table class="form-table">
                <tr>
                    <th scope="row">API URL</th>
                    <td>
                        <input type="text" name="testselector_api_url" value="<?php echo get_option('testselector_api_url', TESTSELECTOR_API_URL); ?>" class="regular-text" />
                        <p class="description">FastAPI backend URL (default: http://18.136.193.4)</p>
                    </td>
                </tr>
                <tr>
                    <th scope="row">Zoho Form ID</th>
                    <td>
                        <input type="text" name="testselector_zoho_form_id" value="<?php echo get_option('testselector_zoho_form_id', ''); ?>" class="regular-text" />
                        <p class="description">Enter your Zoho Form ID for lead capture</p>
                    </td>
                </tr>
            </table>
            <?php submit_button(); ?>
        </form>
        
        <h2>Usage</h2>
        <p>Use the shortcode <code>[testselector_quiz]</code> to display the quiz on any page or post.</p>
        <p>You can also specify a custom Zoho form: <code>[testselector_quiz zoho_form_id="YOUR_FORM_ID"]</code></p>
    </div>
    <?php
}

// Register settings
function testselector_register_settings() {
    register_setting('testselector_settings', 'testselector_api_url');
    register_setting('testselector_settings', 'testselector_zoho_form_id');
}
add_action('admin_init', 'testselector_register_settings');