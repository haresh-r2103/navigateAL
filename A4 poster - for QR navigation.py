from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF

# Paths
qr_image_path = "landing_qr.png"
logo_path = "Ashok-Leyland-Logo.png"
poster_path = "department_locator_poster.jpg"
pdf_path = "department_locator_poster.pdf"

# A4 size at 150 DPI
a4_width, a4_height = (1240, 1754)

# Load QR and logo
qr = Image.open(qr_image_path).resize((400, 400))
logo = Image.open(logo_path).convert("RGBA")

# Resize logo proportionally to fit max width
max_logo_width = 300
logo_ratio = max_logo_width / logo.width
logo = logo.resize((int(logo.width * logo_ratio), int(logo.height * logo_ratio)))

# Create blank A4 poster
poster = Image.new("RGB", (a4_width, a4_height), "white")
draw = ImageDraw.Draw(poster)

# Fonts (fallback if not found)
try:
    font_title = ImageFont.truetype("arialbd.ttf", 60)
    font_subtitle = ImageFont.truetype("arial.ttf", 30)
except:
    font_title = ImageFont.load_default()
    font_subtitle = ImageFont.load_default()

# Helper to center text
def draw_centered_text(text, y, font, color="black"):
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    x = (a4_width - text_width) // 2
    draw.text((x, y), text, font=font, fill=color)
'''
# Place logo centered at top
logo_x = (a4_width - logo.width) // 2
poster.paste(logo, (logo_x, 60), mask=logo)
'''
# Place logo centered at top
logo_x = (a4_width - logo.width) // 2

# Paste logo with/without transparency depending on mode
if logo.mode in ("RGBA", "LA"):
    poster.paste(logo, (logo_x, 60), mask=logo)
else:
    poster.paste(logo, (logo_x, 60))


# Draw title texts
draw_centered_text("Welcome to", 200, font_subtitle)
draw_centered_text("ASHOK LEYLAND", 260, font_title, color="#003366")
draw_centered_text("Scan to Locate the Department you wish to visit", 360, font_subtitle)

# Paste QR code centered
qr_x = (a4_width - qr.width) // 2
poster.paste(qr, (qr_x, 460))

# Footer instructions
draw_centered_text("Point your mobile camera at the QR code", 880, font_subtitle, color="gray")
draw_centered_text("Navigation through Mappls app", 930, font_subtitle, color="gray")

# Save image
poster.save(poster_path)

# Export as PDF
pdf = FPDF(orientation='P', unit='pt', format='A4')
pdf.add_page()
pdf.image(poster_path, x=0, y=0, w=595, h=842)
pdf.output(pdf_path)

print(f"✅ Poster generated and saved as:\n- {poster_path}\n- {pdf_path}")
