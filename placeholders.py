from PIL import Image, ImageDraw, ImageFont
import os

# Ensure the screenshots folder exists
if not os.path.exists('screenshots'):
    os.makedirs('screenshots')

def create_placeholder(filename, text):
    # Create a blank image
    img = Image.new('RGB', (800, 400), color=(200, 200, 200))
    d = ImageDraw.Draw(img)

    # Use default font
    font = ImageFont.load_default()

    # Calculate text size and position using textbbox
    bbox = d.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    position = ((800 - text_width) / 2, (400 - text_height) / 2)

    # Add text to image
    d.text(position, text, fill=(0, 0, 0), font=font)

    # Save the image
    img.save(f'screenshots/{filename}')
    print(f"{filename} created!")

# Create all three placeholder images
create_placeholder('home_page.png', 'Home Page')
create_placeholder('admin_dashboard.png', 'Admin Dashboard')
create_placeholder('email_notification.png', 'Email Notification')
