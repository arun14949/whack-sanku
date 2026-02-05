import base64
import re
import os

# Paths
html_path = "/Users/aru/Downloads/whack-ajmal-main/index.html"
img1_path = "/Users/aru/.gemini/antigravity/brain/ce4bcdf7-eb89-42eb-bf27-ec3b58908630/media__1770294919627.png"
img2_path = "/Users/aru/.gemini/antigravity/brain/ce4bcdf7-eb89-42eb-bf27-ec3b58908630/media__1770294919649.png"

def get_base64(path):
    with open(path, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode('utf-8')

print("Reading images...")
try:
    img1_b64 = get_base64(img1_path)
    img2_b64 = get_base64(img2_path)
except Exception as e:
    print(f"Error reading images: {e}")
    exit(1)

print("Reading index.html...")
with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

# Replace Text
print("Replacing text...")
content = content.replace("Whack Ajmal", "Whack Sanku")
content = content.replace("Ajmal", "Sankar")
content = content.replace("whackAjmalHighScore", "whackSankuHighScore")

# Replace HEADS array
print("Replacing HEADS array...")
heads_pattern = r"const HEADS = \[\s*'data:image/.*?',\s*'data:image/.*?'\s*\];"
new_heads = f"const HEADS = [\n'{img1_b64}',\n'{img2_b64}'\n];"
# Note: The regex might fail if the file content formatting is slightly diff (e.g. newlines).
# Let's try a more robust pattern
heads_pattern = r"const HEADS = \[\s*['\"]data:image/[^'\"]+['\"],\s*['\"]data:image/[^'\"]+['\"]\s*\];"

match = re.search(heads_pattern, content, re.DOTALL)
if match:
    print("Found HEADS array match.")
    content = content.replace(match.group(0), new_heads)
else:
    print("Warning: HEADS array regex did not match. Attempting fallback.")
    # Fallback: simple replace if the structure is known
    # Or just replace the whole script block if we knew it
    pass

# Replace Hero Images
print("Replacing Hero images...")
# Find all hero images and replace src
# <img class="hero-image" src="..."
hero_pattern = r'(<img class="hero-image" src=")(data:image/[^"]+)(")'
# We want to replace the middle group
content = re.sub(hero_pattern, f'\\1{img1_b64}\\3', content)

print("Writing to index.html...")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Done.")
