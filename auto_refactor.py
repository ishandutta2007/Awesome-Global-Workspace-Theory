import os
import re
import subprocess

REPO_DIR = r"C:\Users\ishan\Documents\Projects\Awesome-Global-Workspace-Theory"
README_PATH = os.path.join(REPO_DIR, "README.md")
ASSETS_DIR = os.path.join(REPO_DIR, "assets")
PAGES_DIR = os.path.join(REPO_DIR, "pages")

os.makedirs(ASSETS_DIR, exist_ok=True)
os.makedirs(PAGES_DIR, exist_ok=True)

def run_git(msg):
    # run git add . && git commit -m "msg" && git push using explicit git-dir and work-tree
    cmd_add = f'git --git-dir="{REPO_DIR}\\.git" --work-tree="{REPO_DIR}" add .'
    cmd_commit = f'git --git-dir="{REPO_DIR}\\.git" --work-tree="{REPO_DIR}" commit -m "{msg}"'
    cmd_push = f'git --git-dir="{REPO_DIR}\\.git" --work-tree="{REPO_DIR}" push'
    
    subprocess.run(cmd_add, shell=True, check=True)
    try:
        subprocess.run(cmd_commit, shell=True, check=True)
        subprocess.run(cmd_push, shell=True, check=True)
        print(f"Committed and pushed: {msg}")
    except subprocess.CalledProcessError:
        print(f"Nothing to commit for: {msg}")

with open(README_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# --- STEP 1: Tabularize the bullets ---
def sanitize(name):
    return re.sub(r'[^a-zA-Z0-9]+', '-', name).strip('-').lower() + ".md"

# These are the regex patterns to match the entire bullet lists for each section
patterns = [
    (r"\*\s+\*\*The Symbolic Blackboard Network Era[\s\S]*?(?=\n\*   \*\*The Connectionist|\n---)", 1),
    (r"\*\s+\*\*The Connectionist and Spiking Neural GWT Era[\s\S]*?(?=\n\*   \*\*The Cross-Attention|\n---)", 1),
    (r"\*\s+\*\*The Cross-Attention Latent Bottleneck Era[\s\S]*?(?=\n\*   \*\*The Decentralized|\n---)", 1),
    (r"\*\s+\*\*The Decentralized Multi-Agent Model Context Protocol Era[\s\S]*?(?=\n---)", 1),
    
    (r"-\s+### A\. Latent Bottleneck Workspaces[\s\S]*?(?=\n-\s+### B\.|\n---)", 2),
    (r"-\s+### B\. Competitive Gated Workspaces[\s\S]*?(?=\n-\s+### C\.|\n---)", 2),
    (r"-\s+### C\. Shared Scratchpad Reasoning Workspaces[\s\S]*?(?=\n---)", 2),
    
    (r"\*\s+\*\*Multi-Head Latent Compression Layers \(MLA Blocks\)[\s\S]*?(?=\n\*   \*\*Copy-on-Write|\n---)", 3),
    (r"\*\s+\*\*Copy-on-Write Block Routing\*\*[\s\S]*?(?=\n---)", 3),
    
    (r"\*\s+\*\*The Interconnect Network Bandwidth Wall[\s\S]*?(?=\n\*   \*\*The Representation|\n---)", 4),
    (r"\*\s+\*\*The Representation Collapse Deficit[\s\S]*?(?=\n---)", 4),
    
    (r"\*\s+\*\*Omni-Directional Cross-Sensory Foundation Platforms[\s\S]*?(?=\n\*   \*\*Autonomous Software|\n---)", 5),
    (r"\*\s+\*\*Autonomous Software Engineering & Sandbox Repository Maintenance\*\*[\s\S]*?(?=\n\*   \*\*Multi-Task Autonomous|\n---)", 5),
    (r"\*\s+\*\*Multi-Task Autonomous Humanoid Locomotion & Factory Logistics\*\*[\s\S]*?(?=\n---)", 5),
]

# We will just replace the exact text of the bullets manually
bullets_raw = [
    (r"\*\s+\*\*The Symbolic Blackboard Network Era[\s\S]*?(?=\n\*   \*\*The Connectionist)", 
     "The Symbolic Blackboard Network Era", "1970s", "https://arxiv.org/abs/cs/0312018", 1),
    (r"\*\s+\*\*The Connectionist and Spiking Neural GWT Era[\s\S]*?(?=\n\*   \*\*The Cross-Attention)",
     "The Connectionist and Spiking Neural GWT Era", "2006", "https://doi.org/10.1007/s10458-005-4428-9", 1),
    (r"\*\s+\*\*The Cross-Attention Latent Bottleneck Era[\s\S]*?(?=\n\*   \*\*The Decentralized)",
     "The Cross-Attention Latent Bottleneck Era", "2021", "https://arxiv.org/abs/2103.03206", 1),
    (r"\*\s+\*\*The Decentralized Multi-Agent Model Context Protocol Era[\s\S]*?(?=\n---)",
     "The Decentralized Multi-Agent Model Context Protocol Era", "2024", "https://www.anthropic.com/news/model-context-protocol", 1),
     
    (r"-\s+### A\. Latent Bottleneck Workspaces[\s\S]*?(?=\n-\s+### B\.)",
     "Latent Bottleneck Workspaces (Perceiver Class)", "2021", "https://arxiv.org/abs/2103.03206", 2),
    (r"-\s+### B\. Competitive Gated Workspaces[\s\S]*?(?=\n-\s+### C\.)",
     "Competitive Gated Workspaces (Sparse MoE Routing)", "2017", "https://arxiv.org/abs/1701.06538", 2),
    (r"-\s+### C\. Shared Scratchpad Reasoning Workspaces[\s\S]*?(?=\n---)",
     "Shared Scratchpad Reasoning Workspaces (Thinking Traces)", "2021", "https://arxiv.org/abs/2112.00114", 2),
     
    (r"\*\s+\*\*Multi-Head Latent Compression Layers \(MLA Blocks\)\*\*[\s\S]*?(?=\n\*   \*\*Copy-on-Write)",
     "Multi-Head Latent Compression Layers (MLA Blocks)", "2024", "https://arxiv.org/abs/2405.04434", 3),
    (r"\*\s+\*\*Copy-on-Write Block Routing\*\*[\s\S]*?(?=\n---)",
     "Copy-on-Write Block Routing", "2023", "https://arxiv.org/abs/2309.06180", 3),
     
    (r"\*\s+\*\*The Interconnect Network Bandwidth Wall[\s\S]*?(?=\n\*   \*\*The Representation)",
     "The Interconnect Network Bandwidth Wall (All-to-All Synchronization)", "2022", "https://arxiv.org/abs/2205.05198", 4),
    (r"\*\s+\*\*The Representation Collapse Deficit[\s\S]*?(?=\n---)",
     "The Representation Collapse Deficit (Dead Workspace Channels)", "2021", "https://arxiv.org/abs/2105.04906", 4),
     
    (r"\*\s+\*\*Omni-Directional Cross-Sensory Foundation Platforms[\s\S]*?(?=\n\*   \*\*Autonomous Software)",
     "Omni-Directional Cross-Sensory Foundation Platforms (GPT-4o / Gemini)", "2023", "https://arxiv.org/abs/2312.11805", 5),
    (r"\*\s+\*\*Autonomous Software Engineering & Sandbox Repository Maintenance\*\*[\s\S]*?(?=\n\*   \*\*Multi-Task Autonomous)",
     "Autonomous Software Engineering & Sandbox Repository Maintenance", "2024", "https://arxiv.org/abs/2403.08281", 5),
    (r"\*\s+\*\*Multi-Task Autonomous Humanoid Locomotion & Factory Logistics\*\*[\s\S]*?(?=\n---)",
     "Multi-Task Autonomous Humanoid Locomotion & Factory Logistics", "2023", "https://arxiv.org/abs/2303.03378", 5),
]

def format_row(title, year, link):
    filename = sanitize(title)
    return f"| **{title}** | {year} | [Paper]({link}) |\n"

tables = {
    1: "| Name | Year First Used | Paper Link |\n|---|---|---|\n",
    2: "| Name | Year First Used | Paper Link |\n|---|---|---|\n",
    3: "| Name | Year First Used | Paper Link |\n|---|---|---|\n",
    4: "| Name | Year First Used | Paper Link |\n|---|---|---|\n",
    5: "| Name | Year First Used | Paper Link |\n|---|---|---|\n",
}

for pat, title, year, link, sec in bullets_raw:
    match = re.search(pat, content)
    if match:
        content = content.replace(match.group(0), "")
        tables[sec] += format_row(title, year, link)

# Insert tables at the right places (before the next '---')
for sec in range(1, 6):
    sec_headers = [
        "## 1. The Macro Chronological Evolution",
        "## 2. Core Architectural & Functional Variants",
        "## 3. The Attentional Broadcast Execution Matrix",
        "## 4. Production Engineering Challenges & Cluster Solutions",
        "## 5. Frontier Real-World AI Industrial Applications"
    ]
    header = sec_headers[sec-1]
    
    parts = content.split(header)
    if len(parts) == 2:
        sub_parts = parts[1].split("\n---", 1)
        if len(sub_parts) == 2:
            new_sub_part = sub_parts[0].rstrip() + "\n\n" + tables[sec] + "\n"
            content = parts[0] + header + new_sub_part + "\n---" + sub_parts[1]

with open(README_PATH, "w", encoding="utf-8") as f:
    f.write(content)

run_git("tabularised the bullets")

# --- STEP 2: Detailed Pages ---
for pat, title, year, link, sec in bullets_raw:
    filename = sanitize(title)
    page_content = f"""# {title}

## Overview
First used in **{year}**.

## References
- [Core Resource]({link})

## Architecture
```mermaid
flowchart TD
    A[Input Stream] --> B[{title}]
    B --> C[Global Workspace]
```
"""
    with open(os.path.join(PAGES_DIR, filename), "w", encoding="utf-8") as f:
        f.write(page_content)
        
run_git("detailed pages created")

# --- STEP 3: Emojis and Banner ---
svg_content = """<svg width="800" height="200" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#4facfe;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#00f2fe;stop-opacity:1" />
    </linearGradient>
  </defs>
  <rect width="100%" height="100%" fill="url(#grad)" rx="15" ry="15" />
  <text x="50%" y="50%" font-size="45" font-family="Arial, sans-serif" font-weight="bold" fill="white" dominant-baseline="middle" text-anchor="middle">
    Awesome Global Workspace Theory
    <animate attributeName="opacity" values="0.7;1;0.7" dur="3s" repeatCount="indefinite" />
  </text>
</svg>"""
with open(os.path.join(ASSETS_DIR, "banner.svg"), "w", encoding="utf-8") as f:
    f.write(svg_content)

banner = '<p align="center">\n  <img src="assets/banner.svg" alt="Awesome Global Workspace Theory Banner" />\n</p>\n\n'
content = content.replace("# Awesome-Global-Workspace-Theory", f"# 🚀 Awesome-Global-Workspace-Theory 🧠\n{banner}")

with open(README_PATH, "w", encoding="utf-8") as f:
    f.write(content)

run_git("added emojis and banner")

# --- STEP 4: SEO and Badges (Left) ---
badges_left = '<a href="https://github.com/ishandutta2007/Awesome-Awesome-Awesome"><img src="https://img.shields.io/badge/Awesome-%E2%9C%94-blueviolet?style=flat-square&logo=github" alt="Awesome"/></a><a href="https://discord.gg/jc4xtF58Ve"><img src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord" /></a>'
seo = "🧠 **Global Workspace Theory (GWT)** in Artificial Intelligence is an advanced cognitive architecture designed for Artificial General Intelligence (AGI). This awesome list curates the best models, research, and applications simulating human consciousness via multi-agent routing. 🚀\n\n"

content = content.replace(banner, banner + '<p align="center">\n  ' + badges_left + '\n</p>\n\n' + seo)
with open(README_PATH, "w", encoding="utf-8") as f:
    f.write(content)

run_git("seo optimised and badges to left added")

# --- STEP 5: Badges (Right) ---
badge_right = '<a href="https://github.com/ishandutta2007"><img alt="GitHub followers" src="https://img.shields.io/github/followers/ishandutta2007?label=Follow" /></a>'
content = content.replace('alt="Discord" /></a>', 'alt="Discord" /></a>' + badge_right)
with open(README_PATH, "w", encoding="utf-8") as f:
    f.write(content)

run_git("badges to right added")

# --- STEP 6: Star History ---
folder_name = "Awesome-Global-Workspace-Theory"
star_history = f"""
##  Star History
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
content = content + "\n" + star_history
with open(README_PATH, "w", encoding="utf-8") as f:
    f.write(content)

run_git("star history added")

# --- STEP 7: Fixed star plot ---
content = content.replace("chartrepos", "chart?repos")
with open(README_PATH, "w", encoding="utf-8") as f:
    f.write(content)

run_git("fixed star plot")

# --- STEP 8: Invalid awesome link fixed ---
content = content.replace("https://github.com/sindresorhus/awesome", "https://github.com/ishandutta2007/Awesome-Awesome-Awesome")
with open(README_PATH, "w", encoding="utf-8") as f:
    f.write(content)

run_git("invalid awesome link fixed")

print("All tasks completed successfully.")
