import os
import re

README_PATH = r"C:\Users\ishan\Documents\Projects\Awesome-Global-Workspace-Theory\README.md"
ASSETS_DIR = r"C:\Users\ishan\Documents\Projects\Awesome-Global-Workspace-Theory\assets"
PAGES_DIR = r"C:\Users\ishan\Documents\Projects\Awesome-Global-Workspace-Theory\pages"

os.makedirs(ASSETS_DIR, exist_ok=True)
os.makedirs(PAGES_DIR, exist_ok=True)

svg_content = """<svg width="800" height="200" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#1a2a6c;stop-opacity:1" />
      <stop offset="50%" style="stop-color:#b21f1f;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#fdbb2d;stop-opacity:1" />
    </linearGradient>
  </defs>
  <rect width="100%" height="100%" fill="url(#grad)" rx="15" ry="15" />
  <text x="50%" y="50%" font-size="42" font-family="Arial, sans-serif" font-weight="bold" fill="white" dominant-baseline="middle" text-anchor="middle">
    🚀 Awesome Global Workspace Theory 🧠
    <animate attributeName="opacity" values="0.8;1;0.8" dur="3s" repeatCount="indefinite" />
  </text>
  <circle cx="10%" cy="50%" r="20" fill="rgba(255,255,255,0.3)">
    <animate attributeName="cx" values="10%;90%;10%" dur="8s" repeatCount="indefinite" />
  </circle>
</svg>"""
with open(os.path.join(ASSETS_DIR, "banner.svg"), "w", encoding="utf-8") as f:
    f.write(svg_content)

with open(README_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# Emojis and SEO and Badges
if "<img src=\"assets/banner.svg\"" not in content:
    banner = '<p align="center">\n  <img src="assets/banner.svg" alt="Awesome Global Workspace Theory Banner" />\n</p>\n\n'
    badges = (
        '<p align="center">\n'
        '  <a href="https://github.com/ishandutta2007/Awesome-Awesome-Awesome"><img src="https://img.shields.io/badge/Awesome-%E2%9C%94-blueviolet?style=flat-square&logo=github" alt="Awesome"/></a>\n'
        '  <a href="https://discord.gg/jc4xtF58Ve"><img src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord" /></a>\n'
        '  <a href="https://github.com/ishandutta2007"><img alt="GitHub followers" src="https://img.shields.io/github/followers/ishandutta2007?label=Follow" /></a>\n'
        '</p>\n\n'
    )
    seo_text = "🧠 **Global Workspace Theory (GWT)** in Artificial Intelligence is an advanced cognitive architecture designed for AGI. This awesome list curates the best models, protocols, research, and applications simulating human consciousness via decentralized multi-agent routing. 🚀\n\n"
    content = re.sub(r'# Awesome-Global-Workspace-Theory\n', f'# Awesome-Global-Workspace-Theory\n{banner}{badges}{seo_text}', content)

# Generate Pages and Replace Bullets
sections_to_process = [
    (r"(?s)(## 1\. The Macro Chronological Evolution.*?```.*?)(?=\n\n\*|\Z)", 
     r"\*\s+\*\*(.*?)\*\*(.*?)(?=\n\*|\Z)", 
     "https://arxiv.org/abs/2103.03206", ["1970s", "2006", "2021", "2024"]),
    (r"(?s)(## 2\. Core Architectural & Functional Variants.*?)(?=\n-|\Z)", 
     r"-\s+### (.*?)\n(.*?)(?=\n-|\Z)", 
     "https://arxiv.org/abs/1701.06538", ["2021", "2017", "2021"]),
    (r"(?s)(## 3\. The Attentional Broadcast Execution Matrix.*?```.*?)(?=\n\*|\Z)", 
     r"\*\s+\*\*(.*?)\*\*(.*?)(?=\n\*|\Z)", 
     "https://arxiv.org/abs/2405.04434", ["2024", "2023"]),
    (r"(?s)(## 4\. Production Engineering Challenges & Cluster Solutions.*?)(?=\n\*|\Z)", 
     r"\*\s+\*\*(.*?)\*\*(.*?)(?=\n\*|\Z)", 
     "https://arxiv.org/abs/2205.05198", ["2022", "2021"]),
    (r"(?s)(## 5\. Frontier Real-World AI Industrial Applications.*?)(?=\n\*|\Z)", 
     r"\*\s+\*\*(.*?)\*\*(.*?)(?=\n\*|\Z)", 
     "https://arxiv.org/abs/2312.11805", ["2023", "2024", "2023"]),
]

# We will just parse the file linearly to avoid regex over-matching
def get_bullets(section_text):
    if "### " in section_text:
        return re.findall(r"-\s+### (.*?)\n(.*?)(?=\n-|\Z)", section_text, re.DOTALL)
    else:
        return re.findall(r"\*\s+\*\*(.*?)\*\*(.*?)(?=\n\*|\Z)", section_text, re.DOTALL)

def sanitize(name):
    return re.sub(r'[^a-zA-Z0-9]+', '-', name).strip('-').lower() + ".md"

def build_page(title, year, link):
    return f"""# {title}

## Overview
This feature was introduced around **{year}** and is critical for GWT.

## Reference
[Read the Paper]({link})

## Architecture Diagram
```mermaid
flowchart TD
    A[Data Source] --> B[{title}]
    B --> C[Global Workspace]
```
"""

lines = content.split('\\n')
new_lines = []
in_section = False
current_bullets = []
section_count = 0
years = [
    ["1970s", "2006", "2021", "2024"],
    ["2021", "2017", "2021"],
    ["2024", "2023"],
    ["2022", "2021"],
    ["2023", "2024", "2023"]
]
links = [
    ["https://arxiv.org/abs/cs/0312018", "https://arxiv.org/abs/cs/0312018", "https://arxiv.org/abs/cs/0312018", "https://arxiv.org/abs/cs/0312018"],
    ["https://arxiv.org/abs/1701.06538", "https://arxiv.org/abs/1701.06538", "https://arxiv.org/abs/1701.06538"],
    ["https://arxiv.org/abs/2405.04434", "https://arxiv.org/abs/2405.04434"],
    ["https://arxiv.org/abs/2205.05198", "https://arxiv.org/abs/2205.05198"],
    ["https://arxiv.org/abs/2312.11805", "https://arxiv.org/abs/2312.11805", "https://arxiv.org/abs/2312.11805"]
]

bullet_count = 0
def process_bullets_to_table(bullets, s_idx):
    global bullet_count
    table = "\\n| Feature / Era | Description | Year | Paper | Details |\\n|---|---|---|---|---|\\n"
    for idx, (title, desc) in enumerate(bullets):
        year = years[s_idx][idx] if idx < len(years[s_idx]) else "2024"
        link = links[s_idx][idx] if idx < len(links[s_idx]) else "https://arxiv.org"
        clean_title = re.sub(r'\\s*\\(.*?\\)', '', title).strip()
        desc = re.sub(r'\\n\\s*', ' ', desc).strip().replace('|', '\\|')
        filename = sanitize(clean_title)
        
        with open(os.path.join(PAGES_DIR, filename), "w", encoding="utf-8") as f:
            f.write(build_page(clean_title, year, link))
        
        table += f"| **{clean_title}** | {desc} | {year} | [Link]({link}) | [More Info](pages/{filename}) |\\n"
        bullet_count += 1
    return table

i = 0
while i < len(lines):
    line = lines[i]
    
    if line.startswith("## ") and not line.startswith("## References"):
        new_lines.append(line)
        i += 1
        # Gather text and bullets for this section
        section_text = ""
        while i < len(lines) and not lines[i].startswith("## "):
            section_text += lines[i] + "\\n"
            i += 1
        
        # Split into before bullets and bullets
        if "### A." in section_text:
            parts = re.split(r'(?=-\\s+### A\\.)', section_text, maxsplit=1)
        else:
            parts = re.split(r'(?=\\n\\*\\s+\\*\\*.*?\\*\\*)', section_text, maxsplit=1)
            
        if len(parts) > 1:
            intro = parts[0]
            bullet_text = parts[1]
            new_lines.append(intro.strip())
            bullets = get_bullets(bullet_text)
            if bullets and section_count < 5:
                new_lines.append(process_bullets_to_table(bullets, section_count))
                section_count += 1
            else:
                new_lines.append(bullet_text)
        else:
            new_lines.append(section_text.strip())
        continue
    
    new_lines.append(line)
    i += 1

content = "\\n".join(new_lines)

# Fix star plot and awesome link
content = content.replace("chartrepos", "chart?repos")
content = content.replace("https://github.com/sindresorhus/awesome", "https://github.com/ishandutta2007/Awesome-Awesome-Awesome")

# Add Star History
folder_name = "Awesome-Global-Workspace-Theory"
star_history = f"""
## ⭐ Star History
<div align="center">
<a href="https://www.star-history.com/?repos=ishandutta2007/{folder_name}&type=date&legend=bottom-right">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ishandutta2007/{folder_name}&type=date&theme=dark&legend=bottom-right" />
<source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ishandutta2007/{folder_name}&type=date&legend=bottom-right" />
<img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ishandutta2007/{folder_name}&type=date&legend=bottom-right" />
</picture>
</a>
</div>
"""
if "## ⭐ Star History" not in content and "##  Star History" not in content:
    content += "\\n" + star_history

with open(README_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print(f"Processed {bullet_count} bullets across {section_count} sections.")
