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

# Replace Text - Skipping text replacement as it seems to have worked partially already, 
# but running it again is safe as the target strings won't be found or are idempotent if we check.
# Wait, if "Whack Ajmal" became "Whack Sanku", running replace "Whack Ajmal" again does nothing.
# But if I replaced it already, I should ensure I don't double replace if I had logic like append.
# The previous script was simple replace, so it's safe.

print("Replacing text...")
content = content.replace("Whack Ajmal", "Whack Sanku")
content = content.replace("Ajmal", "Sankar")
content = content.replace("whackAjmalHighScore", "whackSankuHighScore")

# Replace HEADS array
print("Replacing HEADS array...")
# The file content has single quotes and newlines.
# const HEADS = [
# 'data:image...',
# 'data:image...'
# ];
# Regex needs to handle newlines and the specific structure.
# Let's match from "const HEADS = [" to "];"
heads_pattern = r"const HEADS = \[\s*['\"]data:image/[^'\"]+['\"],\s*['\"]data:image/[^'\"]+['\"]\s*\];"
# The previous regex failed. Let's try matching the exact multiline structure.
# We can use re.DOTALL to let . match newlines, but we need to be careful not to match too much.
# Better strategy: Find the start, find the end, replace the block.

start_marker = "const HEADS = ["
end_marker = "];"
start_idx = content.find(start_marker)
if start_idx != -1:
    end_idx = content.find(end_marker, start_idx)
    if end_idx != -1:
        print("Found HEADS array block via markers.")
        # Construct new block
        new_block = f"{start_marker}\n'{img1_b64}',\n'{img2_b64}'\n"
        # We replace the content from start to just before end_marker, or include end_marker.
        # Let's replace up to end_idx (exclusive of ]); so we need to add ]; back or just include it?
        # end_idx is the index of ']', so the block to replace is content[start_idx:end_idx] 
        # actually end_marker is "];" so end_idx is index of "];".
        
        # Let's verify what we are replacing
        old_block = content[start_idx:end_idx+len(end_marker)]
        print(f"Old block start: {old_block[:50]}...")
        
        new_complete_block = f"{start_marker}\n'{img1_b64}',\n'{img2_b64}'\n{end_marker}"
        content = content[:start_idx] + new_complete_block + content[end_idx+len(end_marker):]
        print("Replaced HEADS array.")
    else:
        print("Could not find end of HEADS array.")
else:
    print("Could not find start of HEADS array.")


# Replace Hero Images
# In the previous run, this regex might have worked or failed.
# hero_pattern = r'(<img class="hero-image" src=")(data:image/[^"]+)(")'
# Let's run it again to be sure.
print("Replacing Hero images...")
hero_pattern = r'(<img class="hero-image" src=")(data:image/[^"]+)(")'
content = re.sub(hero_pattern, f'\\1{img1_b64}\\3', content)

print("Writing to index.html...")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Done.")
