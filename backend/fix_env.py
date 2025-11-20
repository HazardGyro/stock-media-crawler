import os

content = """PEXELS_API_KEY=uKYeYjm7cxBAuJAGd3rN1yCtWEeyb61J2i432pzSgYk7KODwm4uuti9s
PIXABAY_API_KEY=53333801-63617953e8b22835286538e81
UNSPLASH_ACCESS_KEY=E0W11O_Sh_oNym69fZNMuo0smsaX1MUygSbJmzMhVf0
"""

with open(".env", "w", encoding="utf-8") as f:
    f.write(content)

print("✅ .env file created successfully with UTF-8 encoding.")
