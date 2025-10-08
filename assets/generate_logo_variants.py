#!/usr/bin/env python3
"""
Generate logo variants for TestSelector.com
Creates header version, favicon, and different aspect ratios
"""

from PIL import Image
import os

# Input file
input_file = "Logo.jpg"
assets_dir = os.path.dirname(os.path.abspath(__file__))
input_path = os.path.join(assets_dir, input_file)

# Load the original image
print(f"Loading {input_file}...")
img = Image.open(input_path)
width, height = img.size
print(f"Original size: {width}x{height}px")

# Convert to RGBA for transparency support
if img.mode != 'RGBA':
    img = img.convert('RGBA')

# --- 1. Header Logo Version (wider, suitable for website header) ---
# Trim white space and create a horizontal version
print("\n1. Creating header logo version...")

# Find the bounding box of non-white content
def get_bbox(image, threshold=250):
    """Get bounding box of non-white pixels"""
    pixels = image.load()
    left, top, right, bottom = width, height, 0, 0

    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y][:3]
            if r < threshold or g < threshold or b < threshold:
                left = min(left, x)
                top = min(top, y)
                right = max(right, x)
                bottom = max(bottom, y)

    return (left, top, right + 1, bottom + 1)

bbox = get_bbox(img)
print(f"Content bounding box: {bbox}")

# Crop to content with some padding
padding = 20
cropped = img.crop((
    max(0, bbox[0] - padding),
    max(0, bbox[1] - padding),
    min(width, bbox[2] + padding),
    min(height, bbox[3] + padding)
))

# Save header version (suitable for website header)
header_width = 300  # Good size for header
header_height = int(cropped.height * (header_width / cropped.width))
header_logo = cropped.resize((header_width, header_height), Image.Resampling.LANCZOS)
header_logo.save(os.path.join(assets_dir, "logo-header.png"), "PNG", optimize=True)
print(f"   ✓ Saved logo-header.png ({header_width}x{header_height}px)")

# Also save a larger version for high-DPI displays
header_2x = cropped.resize((header_width * 2, header_height * 2), Image.Resampling.LANCZOS)
header_2x.save(os.path.join(assets_dir, "logo-header@2x.png"), "PNG", optimize=True)
print(f"   ✓ Saved logo-header@2x.png ({header_width*2}x{header_height*2}px) for retina displays")

# --- 2. Favicon Versions (compass icon only) ---
print("\n2. Creating favicon versions (compass only)...")

# The compass appears to be in the upper portion
# Let's extract just the compass icon
compass_bbox = (bbox[0], bbox[1], bbox[2], bbox[1] + (bbox[2] - bbox[0]))  # Square region around compass
compass_img = img.crop(compass_bbox)

# Make it square by taking the center
compass_size = min(compass_img.width, compass_img.height)
left = (compass_img.width - compass_size) // 2
top = (compass_img.height - compass_size) // 2
compass_square = compass_img.crop((left, top, left + compass_size, top + compass_size))

# Generate all required favicon sizes
favicon_sizes = [16, 32, 48, 64, 128, 180, 192, 512]
favicons = []

for size in favicon_sizes:
    favicon = compass_square.resize((size, size), Image.Resampling.LANCZOS)
    filename = f"favicon-{size}x{size}.png"
    favicon.save(os.path.join(assets_dir, filename), "PNG", optimize=True)
    favicons.append((filename, size))
    print(f"   ✓ Saved {filename}")

# Create .ico file with multiple sizes (16, 32, 48)
ico_sizes = [16, 32, 48]
ico_images = [compass_square.resize((s, s), Image.Resampling.LANCZOS) for s in ico_sizes]
ico_images[0].save(
    os.path.join(assets_dir, "favicon.ico"),
    format='ICO',
    sizes=[(s, s) for s in ico_sizes]
)
print(f"   ✓ Saved favicon.ico (multi-resolution: {', '.join(map(str, ico_sizes))})")

# Apple touch icon (special case)
apple_touch = compass_square.resize((180, 180), Image.Resampling.LANCZOS)
apple_touch.save(os.path.join(assets_dir, "apple-touch-icon.png"), "PNG", optimize=True)
print(f"   ✓ Saved apple-touch-icon.png (180x180px)")

# --- 3. Different Aspect Ratios ---
print("\n3. Creating different aspect ratio versions...")

# Get the cropped version (with minimal whitespace)
content_img = cropped

# 2:1 aspect ratio (wide banner)
aspect_2_1_width = 800
aspect_2_1_height = 400
if content_img.width / content_img.height > 2:
    # Already wider than 2:1, just resize
    logo_2_1 = content_img.resize((aspect_2_1_width, aspect_2_1_height), Image.Resampling.LANCZOS)
else:
    # Scale to fit height, then crop width
    scale = aspect_2_1_height / content_img.height
    scaled_width = int(content_img.width * scale)
    temp = content_img.resize((scaled_width, aspect_2_1_height), Image.Resampling.LANCZOS)
    # Center crop
    left = (scaled_width - aspect_2_1_width) // 2
    logo_2_1 = temp.crop((left, 0, left + aspect_2_1_width, aspect_2_1_height))

logo_2_1.save(os.path.join(assets_dir, "logo-2-1.png"), "PNG", optimize=True)
print(f"   ✓ Saved logo-2-1.png ({aspect_2_1_width}x{aspect_2_1_height}px, 2:1 aspect ratio)")

# 4:3 aspect ratio
aspect_4_3_width = 800
aspect_4_3_height = 600
if content_img.width / content_img.height > 4/3:
    # Wider than 4:3, fit to height
    scale = aspect_4_3_height / content_img.height
    scaled_width = int(content_img.width * scale)
    temp = content_img.resize((scaled_width, aspect_4_3_height), Image.Resampling.LANCZOS)
    left = (scaled_width - aspect_4_3_width) // 2
    logo_4_3 = temp.crop((left, 0, left + aspect_4_3_width, aspect_4_3_height))
else:
    # Taller than 4:3, fit to width
    scale = aspect_4_3_width / content_img.width
    scaled_height = int(content_img.height * scale)
    temp = content_img.resize((aspect_4_3_width, scaled_height), Image.Resampling.LANCZOS)
    top = (scaled_height - aspect_4_3_height) // 2
    logo_4_3 = temp.crop((0, top, aspect_4_3_width, top + aspect_4_3_height))

logo_4_3.save(os.path.join(assets_dir, "logo-4-3.png"), "PNG", optimize=True)
print(f"   ✓ Saved logo-4-3.png ({aspect_4_3_width}x{aspect_4_3_height}px, 4:3 aspect ratio)")

# 16:9 aspect ratio (widescreen)
aspect_16_9_width = 1920
aspect_16_9_height = 1080
if content_img.width / content_img.height > 16/9:
    # Wider than 16:9, fit to height
    scale = aspect_16_9_height / content_img.height
    scaled_width = int(content_img.width * scale)
    temp = content_img.resize((scaled_width, aspect_16_9_height), Image.Resampling.LANCZOS)
    left = (scaled_width - aspect_16_9_width) // 2
    logo_16_9 = temp.crop((left, 0, left + aspect_16_9_width, aspect_16_9_height))
else:
    # Taller than 16:9, fit to width
    scale = aspect_16_9_width / content_img.width
    scaled_height = int(content_img.height * scale)
    temp = content_img.resize((aspect_16_9_width, scaled_height), Image.Resampling.LANCZOS)
    top = (scaled_height - aspect_16_9_height) // 2
    logo_16_9 = temp.crop((0, top, aspect_16_9_width, top + aspect_16_9_height))

logo_16_9.save(os.path.join(assets_dir, "logo-16-9.png"), "PNG", optimize=True)
print(f"   ✓ Saved logo-16-9.png ({aspect_16_9_width}x{aspect_16_9_height}px, 16:9 aspect ratio)")

# Square version (1:1) - useful for social media
square_size = 1200
if content_img.width > content_img.height:
    # Wider, fit to height
    scale = square_size / content_img.height
    scaled_width = int(content_img.width * scale)
    temp = content_img.resize((scaled_width, square_size), Image.Resampling.LANCZOS)
    left = (scaled_width - square_size) // 2
    logo_square = temp.crop((left, 0, left + square_size, square_size))
else:
    # Taller, fit to width
    scale = square_size / content_img.width
    scaled_height = int(content_img.height * scale)
    temp = content_img.resize((square_size, scaled_height), Image.Resampling.LANCZOS)
    top = (scaled_height - square_size) // 2
    logo_square = temp.crop((0, top, square_size, top + square_size))

logo_square.save(os.path.join(assets_dir, "logo-square.png"), "PNG", optimize=True)
print(f"   ✓ Saved logo-square.png ({square_size}x{square_size}px, 1:1 aspect ratio)")

# --- 4. Create site.webmanifest for PWA ---
print("\n4. Creating site.webmanifest...")

manifest_content = """{
  "name": "TestSelector",
  "short_name": "TestSelector",
  "description": "Find your perfect English test in 3 minutes",
  "icons": [
    {
      "src": "/assets/favicon-192x192.png",
      "sizes": "192x192",
      "type": "image/png"
    },
    {
      "src": "/assets/favicon-512x512.png",
      "sizes": "512x512",
      "type": "image/png"
    }
  ],
  "theme_color": "#2563eb",
  "background_color": "#ffffff",
  "display": "standalone"
}"""

with open(os.path.join(assets_dir, "site.webmanifest"), "w") as f:
    f.write(manifest_content)
print("   ✓ Saved site.webmanifest")

# --- Summary ---
print("\n" + "="*60)
print("✅ Logo variant generation complete!")
print("="*60)
print("\nGenerated files:")
print("\n📁 Header/Website Logos:")
print("   • logo-header.png (300px width, for website header)")
print("   • logo-header@2x.png (600px width, for retina displays)")
print("\n🎯 Favicons:")
print("   • favicon.ico (multi-resolution: 16, 32, 48)")
print("   • favicon-16x16.png")
print("   • favicon-32x32.png")
print("   • favicon-48x48.png")
print("   • favicon-64x64.png")
print("   • favicon-128x128.png")
print("   • favicon-180x180.png (also apple-touch-icon.png)")
print("   • favicon-192x192.png (for Android)")
print("   • favicon-512x512.png (for Android/PWA)")
print("\n📐 Different Aspect Ratios:")
print("   • logo-2-1.png (800x400, 2:1 wide banner)")
print("   • logo-4-3.png (800x600, 4:3 standard)")
print("   • logo-16-9.png (1920x1080, 16:9 widescreen)")
print("   • logo-square.png (1200x1200, 1:1 for social media)")
print("\n⚙️  Configuration:")
print("   • site.webmanifest (PWA configuration)")
print("\n" + "="*60)
print("\n💡 Next steps:")
print("1. Review the generated files in the assets/ folder")
print("2. Use logo-header.png in your WordPress header")
print("3. Add favicon HTML tags to your WordPress theme")
print("4. Upload favicons to WordPress root directory")
print("\nExample HTML for favicon:")
print('  <link rel="icon" type="image/x-icon" href="/assets/favicon.ico">')
print('  <link rel="icon" sizes="16x16" href="/assets/favicon-16x16.png">')
print('  <link rel="icon" sizes="32x32" href="/assets/favicon-32x32.png">')
print('  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">')
print('  <link rel="manifest" href="/assets/site.webmanifest">')
