#!/usr/bin/env python3
"""
Logo Variant Generator v2 - Fixed Version
- Compass ONLY for favicons (no text)
- Proper whitespace trimming for aspect ratios
- Clean, professional outputs
"""

from PIL import Image
import os

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))
assets_dir = script_dir

# Brand colors extracted from logo
BRAND_COLORS = {
    "primary": "#222f40",      # Dark blue from compass/text
    "primary_dark": "#1a2430",  # Darker shade
    "primary_light": "#2d3f56", # Lighter shade
    "accent": "#3498db",        # Bright blue for CTAs
    "success": "#27ae60",       # Green for success states
    "warning": "#f39c12",       # Orange for warnings
    "danger": "#e74c3c",        # Red for errors
    "neutral_50": "#f8f9fa",    # Very light gray
    "neutral_100": "#e9ecef",   # Light gray
    "neutral_200": "#dee2e6",   # Medium-light gray
    "neutral_600": "#6c757d",   # Medium gray
    "neutral_800": "#343a40",   # Dark gray
    "neutral_900": "#212529",   # Very dark gray
}

def get_content_bbox(image, threshold=250):
    """Get bounding box of actual content (non-white pixels)"""
    width, height = image.size
    pixels = image.load()

    left, top, right, bottom = width, height, 0, 0

    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y][:3]
            # If pixel is not white/near-white
            if r < threshold or g < threshold or b < threshold:
                left = min(left, x)
                top = min(top, y)
                right = max(right, x)
                bottom = max(bottom, y)

    return (left, top, right + 1, bottom + 1)

def extract_compass_only(image, bbox):
    """Extract ONLY the compass icon (top portion, no text)"""
    width = bbox[2] - bbox[0]
    height = bbox[3] - bbox[1]

    # The compass is in the top ~40% of the content
    # Calculate compass bounding box
    compass_height = int(height * 0.38)  # Top 38% contains the compass
    compass_bbox = (bbox[0], bbox[1], bbox[2], bbox[1] + compass_height)

    compass_img = image.crop(compass_bbox)

    # Make it perfectly square by using the larger dimension
    compass_width = compass_bbox[2] - compass_bbox[0]
    compass_height_actual = compass_bbox[3] - compass_bbox[1]

    size = max(compass_width, compass_height_actual)

    # Create square canvas
    square = Image.new('RGB', (size, size), 'white')

    # Center the compass
    x_offset = (size - compass_width) // 2
    y_offset = (size - compass_height_actual) // 2
    square.paste(compass_img, (x_offset, y_offset))

    return square

def create_aspect_ratio_version(image, bbox, target_width, target_height, name):
    """Create aspect ratio version by trimming whitespace only"""
    # Crop to content with minimal padding
    padding = 30
    cropped = image.crop((
        max(0, bbox[0] - padding),
        max(0, bbox[1] - padding),
        min(image.width, bbox[2] + padding),
        min(image.height, bbox[3] + padding)
    ))

    # Calculate scaling to fit target aspect ratio
    content_width = cropped.width
    content_height = cropped.height

    target_ratio = target_width / target_height
    content_ratio = content_width / content_height

    if content_ratio > target_ratio:
        # Content is wider - scale by width
        new_width = target_width
        new_height = int(content_height * (target_width / content_width))
    else:
        # Content is taller - scale by height
        new_height = target_height
        new_width = int(content_width * (target_height / content_height))

    # Resize maintaining aspect ratio
    resized = cropped.resize((new_width, new_height), Image.Resampling.LANCZOS)

    # Create final canvas with target size
    final = Image.new('RGB', (target_width, target_height), 'white')

    # Center the content
    x_offset = (target_width - new_width) // 2
    y_offset = (target_height - new_height) // 2
    final.paste(resized, (x_offset, y_offset))

    return final

# Main execution
print("=" * 70)
print("Logo Variant Generator v2 - Fixed Version")
print("=" * 70)

# Load original logo
logo_path = os.path.join(assets_dir, "Logo.jpg")
print(f"\nLoading {logo_path}...")
img = Image.open(logo_path)
print(f"Original size: {img.width}x{img.height}px")

# Get content bounding box
bbox = get_content_bbox(img)
print(f"Content bounding box: {bbox}")
content_width = bbox[2] - bbox[0]
content_height = bbox[3] - bbox[1]
print(f"Content dimensions: {content_width}x{content_height}px")

# 1. Header logo (full logo with text, trimmed)
print("\n1. Creating header logo versions...")
padding = 20
header_img = img.crop((
    max(0, bbox[0] - padding),
    max(0, bbox[1] - padding),
    min(img.width, bbox[2] + padding),
    min(img.height, bbox[3] + padding)
))

# Standard header (300px wide)
header_width = 300
header_height = int(header_img.height * (header_width / header_img.width))
header_logo = header_img.resize((header_width, header_height), Image.Resampling.LANCZOS)
header_logo.save(os.path.join(assets_dir, "logo-header.png"), "PNG", optimize=True)
print(f"   ✓ Saved logo-header.png ({header_width}x{header_height}px)")

# Retina header (600px wide)
header_2x_width = 600
header_2x_height = int(header_img.height * (header_2x_width / header_img.width))
header_2x = header_img.resize((header_2x_width, header_2x_height), Image.Resampling.LANCZOS)
header_2x.save(os.path.join(assets_dir, "logo-header@2x.png"), "PNG", optimize=True)
print(f"   ✓ Saved logo-header@2x.png ({header_2x_width}x{header_2x_height}px)")

# 2. Favicon versions (compass ONLY, no text)
print("\n2. Creating favicon versions (compass only, NO text)...")
compass_square = extract_compass_only(img, bbox)

favicon_sizes = [16, 32, 48, 64, 128, 180, 192, 512]
favicon_images = []

for size in favicon_sizes:
    favicon = compass_square.resize((size, size), Image.Resampling.LANCZOS)
    filename = f"favicon-{size}x{size}.png"
    favicon.save(os.path.join(assets_dir, filename), "PNG", optimize=True)

    if size in [16, 32, 48]:
        favicon_images.append(favicon)

    if size == 180:
        # Apple touch icon
        favicon.save(os.path.join(assets_dir, "apple-touch-icon.png"), "PNG", optimize=True)
        print(f"   ✓ Saved apple-touch-icon.png ({size}x{size}px)")

print(f"   ✓ Saved favicon-16x16.png through favicon-512x512.png (8 sizes)")

# Create multi-resolution .ico file
favicon_images[0].save(
    os.path.join(assets_dir, "favicon.ico"),
    format='ICO',
    sizes=[(16, 16), (32, 32), (48, 48)]
)
print("   ✓ Saved favicon.ico (multi-resolution: 16, 32, 48)")

# 3. Aspect ratio versions (full logo, trimmed whitespace)
print("\n3. Creating aspect ratio versions (full logo, trimmed whitespace)...")

# 1:1 Square (for social media)
square_size = 1200
square_img = img.crop((
    max(0, bbox[0] - 50),
    max(0, bbox[1] - 50),
    min(img.width, bbox[2] + 50),
    min(img.height, bbox[3] + 50)
))
# Center in square canvas
square_canvas = Image.new('RGB', (square_size, square_size), 'white')
scale_factor = min(square_size / square_img.width, square_size / square_img.height) * 0.9
new_width = int(square_img.width * scale_factor)
new_height = int(square_img.height * scale_factor)
resized_square = square_img.resize((new_width, new_height), Image.Resampling.LANCZOS)
x_offset = (square_size - new_width) // 2
y_offset = (square_size - new_height) // 2
square_canvas.paste(resized_square, (x_offset, y_offset))
square_canvas.save(os.path.join(assets_dir, "logo-square.png"), "PNG", optimize=True)
print(f"   ✓ Saved logo-square.png ({square_size}x{square_size}px, 1:1 aspect ratio)")

# 16:9 Widescreen
aspect_16_9 = create_aspect_ratio_version(img, bbox, 1920, 1080, "16:9")
aspect_16_9.save(os.path.join(assets_dir, "logo-16-9.png"), "PNG", optimize=True)
print("   ✓ Saved logo-16-9.png (1920x1080px, 16:9 aspect ratio)")

# 4:3 Standard
aspect_4_3 = create_aspect_ratio_version(img, bbox, 800, 600, "4:3")
aspect_4_3.save(os.path.join(assets_dir, "logo-4-3.png"), "PNG", optimize=True)
print("   ✓ Saved logo-4-3.png (800x600px, 4:3 aspect ratio)")

# 2:1 Wide banner
aspect_2_1 = create_aspect_ratio_version(img, bbox, 1200, 600, "2:1")
aspect_2_1.save(os.path.join(assets_dir, "logo-2-1.png"), "PNG", optimize=True)
print("   ✓ Saved logo-2-1.png (1200x600px, 2:1 aspect ratio)")

# 4. Create site.webmanifest for PWA
print("\n4. Creating site.webmanifest...")
manifest = """{
    "name": "TestSelector",
    "short_name": "TestSelector",
    "description": "Find your perfect English language test in 60 seconds",
    "start_url": "/",
    "display": "standalone",
    "background_color": "#ffffff",
    "theme_color": "#222f40",
    "icons": [
        {
            "src": "/favicon-192x192.png",
            "sizes": "192x192",
            "type": "image/png"
        },
        {
            "src": "/favicon-512x512.png",
            "sizes": "512x512",
            "type": "image/png"
        }
    ]
}"""

with open(os.path.join(assets_dir, "site.webmanifest"), "w") as f:
    f.write(manifest)
print("   ✓ Saved site.webmanifest")

# 5. Create brand color palette reference
print("\n5. Creating brand-colors.json reference...")
import json

with open(os.path.join(assets_dir, "brand-colors.json"), "w") as f:
    json.dump(BRAND_COLORS, f, indent=2)
print("   ✓ Saved brand-colors.json")

print("\n" + "=" * 70)
print("✅ Logo variant generation complete!")
print("=" * 70)
print("\nGenerated files:")
print("  • Header logos: logo-header.png, logo-header@2x.png")
print("  • Favicons: favicon.ico, favicon-*.png (8 sizes), apple-touch-icon.png")
print("  • Aspect ratios: logo-square.png, logo-16-9.png, logo-4-3.png, logo-2-1.png")
print("  • Config: site.webmanifest, brand-colors.json")
print("\nKey improvements:")
print("  ✓ Favicon uses compass ONLY (no text)")
print("  ✓ Aspect ratios properly trimmed (no stretching/cutting)")
print("  ✓ Brand color palette extracted and documented")
print("=" * 70)
