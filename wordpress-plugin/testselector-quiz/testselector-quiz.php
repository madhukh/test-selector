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
define('TESTSELECTOR_API_URL', 'https://18.136.193.4'); // Your EC2 instance with SSL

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

// Register the quiz shortcode - BOTH iframe and button options
function testselector_quiz_shortcode($atts) {
    $atts = shortcode_atts(array(
        'height' => '900',
        'mode' => 'iframe', // 'iframe' or 'button'
        'button_text' => 'Take the Test Selector Quiz →',
        'button_style' => 'primary'
    ), $atts);
    
    ob_start();
    
    if ($atts['mode'] === 'button') {
        // Button mode - opens quiz in new window
        ?>
        <div class="testselector-quiz-button-container" style="text-align: center; margin: 30px 0;">
            <a href="<?php echo TESTSELECTOR_API_URL; ?>/static/index.html" 
               target="_blank"
               class="testselector-quiz-button <?php echo esc_attr($atts['button_style']); ?>"
               style="display: inline-block; padding: 18px 40px; background: #3b5bff; color: white; text-decoration: none; border-radius: 8px; font-size: 18px; font-weight: bold; box-shadow: 0 4px 6px rgba(59, 91, 255, 0.3); transition: transform 0.2s;">
                <?php echo esc_html($atts['button_text']); ?>
            </a>
            <p style="margin-top: 15px; color: #666;">Find your perfect English test in just 3 minutes</p>
        </div>
        <?php
    } else {
        // Iframe mode - embed quiz directly
        ?>
        <div id="testselector-quiz-container" class="testselector-quiz">
            <iframe 
                src="<?php echo TESTSELECTOR_API_URL; ?>/static/index.html" 
                width="100%" 
                height="<?php echo esc_attr($atts['height']); ?>" 
                frameborder="0"
                style="border: none; border-radius: 8px;"
                allow="fullscreen">
            </iframe>
        </div>
        <?php
    }
    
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