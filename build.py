import os
import subprocess

os.chdir(r"C:\Users\ishan\Documents\Projects\Awesome-Orbital-Mechanics")

def run(cmd):
    try:
        subprocess.run(cmd, shell=True, check=True)
    except subprocess.CalledProcessError:
        pass # Ignore git push failures

with open("README.md", "r", encoding="utf-8") as f:
    content = f.read()

# Step 1
old_table = """| Product | Description | Pricing | Free Tier Limit |
|---------|-------------|---------|-----------------|
| **[Orekit](https://orekit.org)** | Powerful Java library for operational space flight dynamics. | Free (Open Source) | Unlimited |
| **[Poliastro](https://poliastro.space)** | Pure Python library for astrodynamics and orbital mechanics. | Free (Open Source) | Unlimited |
| **[General Mission Analysis Tool (GMAT)](https://gmat.gsfc.nasa.gov)** | NASA's open framework for mission design and optimization. | Free (Open Source) | Unlimited |"""

new_table = """| Product | Description | Pricing | Free Tier Limit | Company Size |
|---------|-------------|---------|-----------------|--------------|
| **[General Mission Analysis Tool (GMAT)](https://gmat.gsfc.nasa.gov)** | NASA's open framework for mission design and optimization. | Free (Open Source) | Unlimited | $30B (NASA) |
| **[Orekit](https://orekit.org)** | Powerful Java library for operational space flight dynamics. | Free (Open Source) | Unlimited | $300M (CS Group) |
| **[Poliastro](https://poliastro.space)** | Pure Python library for astrodynamics and orbital mechanics. | Free (Open Source) | Unlimited | N/A (Open Source) |"""
content = content.replace(old_table, new_table)
with open("README.md", "w", encoding="utf-8") as f: f.write(content)
run('git add . && git commit -m "Added company size and sorted the SaaS based on that" && git push')

# Step 2
with open("README.md", "r", encoding="utf-8") as f: content = f.read()
old_repos = """- **[Orekit](https://github.com/CS-SI/orekit)** — Mature, high-fidelity Java library used in real missions. Excellent for precise orbit determination.<grok-card data-id="804ace" data-type="citation_card" data-plain-type="render_inline_citation" ></grok-card>

- **[Poliastro](https://github.com/poliastro/poliastro)** — Modern Python package for quick orbital analysis and visualization. Great for prototyping.<grok-card data-id="f809d1" data-type="citation_card" data-plain-type="render_inline_citation" ></grok-card>

- **[GMAT](https://github.com/agiweb/gmat)** — NASA's configurable mission analysis tool with GUI and scripting.<grok-card data-id="2f9826" data-type="citation_card" data-plain-type="render_inline_citation" ></grok-card>"""

new_repos = """- **[Poliastro](https://github.com/poliastro/poliastro)** [![GitHub stars](https://img.shields.io/github/stars/poliastro/poliastro?style=social&color=white)](https://github.com/poliastro/poliastro/stargazers) — Modern Python package for quick orbital analysis and visualization. Great for prototyping.<grok-card data-id="f809d1" data-type="citation_card" data-plain-type="render_inline_citation" ></grok-card>

- **[Orekit](https://github.com/CS-SI/orekit)** [![GitHub stars](https://img.shields.io/github/stars/CS-SI/orekit?style=social&color=white)](https://github.com/CS-SI/orekit/stargazers) — Mature, high-fidelity Java library used in real missions. Excellent for precise orbit determination.<grok-card data-id="804ace" data-type="citation_card" data-plain-type="render_inline_citation" ></grok-card>

- **[GMAT](https://github.com/agiweb/gmat)** [![GitHub stars](https://img.shields.io/github/stars/agiweb/gmat?style=social&color=white)](https://github.com/agiweb/gmat/stargazers) — NASA's configurable mission analysis tool with GUI and scripting.<grok-card data-id="2f9826" data-type="citation_card" data-plain-type="render_inline_citation" ></grok-card>"""
content = content.replace(old_repos, new_repos)
with open("README.md", "w", encoding="utf-8") as f: f.write(content)
run('git add . && git commit -m "Added github stars and sorted the opensource based on that" && git push')

# Step 3
os.makedirs("assets", exist_ok=True)
svg = """<svg width='800' height='200' xmlns='http://www.w3.org/2000/svg'><rect width='100%' height='100%' fill='url(#grad1)' rx='15'/><defs><linearGradient id='grad1' x1='0%' y1='0%' x2='100%' y2='100%'><stop offset='0%' style='stop-color:#1e3c72;stop-opacity:1' /><stop offset='100%' style='stop-color:#2a5298;stop-opacity:1' /></linearGradient></defs><text x='50%' y='40%' font-family='Arial, sans-serif' font-size='40' font-weight='bold' fill='#ffffff' text-anchor='middle' dominant-baseline='middle'>Awesome Orbital Mechanics</text><text x='50%' y='65%' font-family='Arial, sans-serif' font-size='20' fill='#e0e0e0' text-anchor='middle' dominant-baseline='middle'>Top Softwares &amp; Open-Source Alternatives</text><circle cx='100' cy='100' r='10' fill='#ffcc00'><animate attributeName='r' values='10;15;10' dur='2s' repeatCount='indefinite' /></circle></svg>"""
with open("assets/banner.svg", "w", encoding="utf-8") as f: f.write(svg)
with open("README.md", "r", encoding="utf-8") as f: content = f.read()
content = content.replace("# Awesome-Orbital-Mechanics", "![Banner](assets/banner.svg)\n\n# Awesome-Orbital-Mechanics")
with open("README.md", "w", encoding="utf-8") as f: f.write(content)
run('git add . && git commit -m "added banner" && git push')

# Step 4
with open("README.md", "r", encoding="utf-8") as f: content = f.read()
content = content.replace("## Top Orbital Mechanics Softwares & Open-Source Alternatives", "## 🌌 Top Orbital Mechanics Softwares & Open-Source Alternatives")
content = content.replace("## SaaS / Cloud-Hosted or Commercial Orbital Mechanics Software", "## ☁️ SaaS / Cloud-Hosted or Commercial Orbital Mechanics Software")
content = content.replace("## Open-Source / Self-Hosted Alternatives", "## 🛠️ Open-Source / Self-Hosted Alternatives")
content = content.replace("## Comparison", "## 📊 Comparison")
content = content.replace("## Getting Started", "## 🏁 Getting Started")
content = content.replace("## Contributing", "## 🤝 Contributing")
with open("README.md", "w", encoding="utf-8") as f: f.write(content)
run('git add . && git commit -m "added emojis" && git push')

# Step 5
with open("README.md", "r", encoding="utf-8") as f: content = f.read()
old_seo = "A curated guide to leading **orbital mechanics softwares** (like Orekit, Poliastro, General Mission Analysis Tool (GMAT)) and their **open-source/self-hosted equivalents**."
new_seo = "A curated guide to leading **orbital mechanics softwares** (like Orekit, Poliastro, General Mission Analysis Tool (GMAT)) and their **open-source/self-hosted equivalents**. This ultimate directory is designed for aerospace engineers, researchers, and hobbyists looking for the best tools in orbit propagation, astrodynamics, mission design, and space trajectory analysis."
content = content.replace(old_seo, new_seo)
with open("README.md", "w", encoding="utf-8") as f: f.write(content)
run('git add . && git commit -m "seo optimised" && git push')

# Step 6
with open("README.md", "r", encoding="utf-8") as f: content = f.read()
badges_left = '<a href="https://github.com/ishandutta2007/Awesome-Awesome-Awesome"><img src="https://img.shields.io/badge/Awesome-%E2%9C%94-blueviolet?style=flat-square&logo=github" alt="Awesome"/></a><a href="https://discord.gg/jc4xtF58Ve"><img src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord" /></a>'
content = content.replace("# Awesome-Orbital-Mechanics", f'# Awesome-Orbital-Mechanics\n\n<div align="center">\n{badges_left}\n</div>\n')
with open("README.md", "w", encoding="utf-8") as f: f.write(content)
run('git add . && git commit -m "badges to left added" && git push')

# Step 7
with open("README.md", "r", encoding="utf-8") as f: content = f.read()
badge_right = '<a href="https://github.com/ishandutta2007"><img alt="GitHub followers" src="https://img.shields.io/github/followers/ishandutta2007?label=Follow" /></a>'
content = content.replace("</div>\n", f'{badge_right}\n</div>\n')
with open("README.md", "w", encoding="utf-8") as f: f.write(content)
run('git add . && git commit -m "badges to right added" && git push')

# Step 8
with open("README.md", "r", encoding="utf-8") as f: content = f.read()
star_history = """\n\n## ⭐ Star History
<div align="center">
<a href="https://www.star-history.com/?repos=ishandutta2007%2FAwesome-Orbital-Mechanics&type=date&legend=bottom-right">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ishandutta2007/Awesome-Orbital-Mechanics&type=date&theme=dark&legend=bottom-right" />
<source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ishandutta2007/Awesome-Orbital-Mechanics&type=date&legend=bottom-right" />
<img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ishandutta2007/Awesome-Orbital-Mechanics&type=date&legend=bottom-right" />
</picture>
</a>
</div>\n"""
content += star_history
with open("README.md", "w", encoding="utf-8") as f: f.write(content)
run('git add . && git commit -m "star history added" && git push')

# Step 9
with open("README.md", "r", encoding="utf-8") as f: content = f.read()
content = content.replace("chartrepos", "chart?repos")
with open("README.md", "w", encoding="utf-8") as f: f.write(content)
run('git add . && git commit -m "fixed star plot" && git push')

# Step 10
with open("README.md", "r", encoding="utf-8") as f: content = f.read()
content = content.replace("https://github.com/sindresorhus/awesome", "https://github.com/ishandutta2007/Awesome-Awesome-Awesome")
with open("README.md", "w", encoding="utf-8") as f: f.write(content)
run('git add . && git commit -m "invalid awesome link fixed" && git push')
