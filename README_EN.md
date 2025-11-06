# PokeAnalyzer-gen6 - Pokemon Battle Data Viewer

![Python](https://img.shields.io/badge/Python-3.7%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![Generation](https://img.shields.io/badge/Generation-6_(XY%2FORAS)-red)

A GUI application that instantly displays type matchups, base stats, and actual speed values when you enter a Pokemon's name.

**Supported Generation**: Generation 6 (Pokemon X・Y / Omega Ruby・Alpha Sapphire)  
**Final Pokedex No**: 719 Diancie

Originally created as a JavaFX version around 2015, ported to Python in 2025.

[日本語README](README.md)

![Screenshot](screenshot.png)

## Features

✨ **Simple and intuitive UI** - Just type Pokemon name  
📊 **Detailed information** - Types, abilities, base stats, actual speed values  
🎯 **Type matchup visualization** - 4x weak, 2x weak, resistances, immunities at a glance  
⚡ **Real-time updates** - Information updates as you type  
🖥️ **Cross-platform** - Works on Windows, Linux, macOS, Chromebook (Crostini)

## Requirements

- Python 3.7+
- Tkinter (usually comes with Python)

### Installation of Dependencies

```bash
# Install Tkinter if needed
# Ubuntu/Debian
sudo apt install python3-tk

# Fedora
sudo dnf install python3-tkinter

# macOS (with Homebrew)
brew install python-tk
```

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/pokeanalyzer-gen6.git
cd pokeanalyzer-gen6

# Run
python3 pokeanalyzer_gen6.py
```

## Usage

1. Launch the application
2. Type Pokemon name in the text box (e.g., `ピカチュウ`)
3. Information will be displayed on exact match

**Note**: Pokemon names must be entered in Japanese (original names).

### Displayed Information

#### Basic Information
- **Type1 / Type2**: Pokemon types
- **Ability1 / Ability2 / Hidden Ability**: Regular and hidden abilities

#### Base Stats
- **H** (HP), **A** (Attack), **B** (Defense), **C** (Sp.Atk), **D** (Sp.Def), **S** (Speed)

#### Actual Speed Values (Level 50)
- **Max Speed**: IV31, EV252, positive nature (Jolly/Timid etc.)
- **Quasi-max**: IV31, EV252, neutral nature
- **No investment**: IV31, EV0, neutral nature

#### Type Matchups
- **4x weak**: 4x damage
- **2x weak**: 2x damage
- **1/2 resist**: Half damage
- **1/4 resist**: Quarter damage
- **Immune**: No damage

## File Structure

```
pokeanalyzer-gen6/
├── pokeanalyzer_gen6.py  # Main program
├── pData.xml             # Pokemon data (up to Gen6)
├── Types.xml             # Type matchup data
├── README.md             # Japanese README
├── README_EN.md          # This file (English)
├── screenshot.png        # Screenshot
├── javafx_version.gif    # Original JavaFX version screenshot
└── LICENSE               # MIT License
```

### Data Files

#### `pData.xml`
Contains basic data for all Pokemon up to Generation 6:
- Pokedex number (001~719 + Mega Evolutions)
- Pokemon name
- Types (1st, 2nd)
- Base stats (H, A, B, C, D, S)
- Abilities (regular 1, 2, hidden)

#### `Types.xml`
Contains matchup data for all 18 types:
- Normal, Fire, Water, Electric, Grass, Ice, Fighting, Poison, Ground
- Flying, Psychic, Bug, Rock, Ghost, Dragon, Dark, Steel, Fairy

## How It Works

### Type Matchup Calculation

Multiplies Type1 and Type2 (if exists) matchups.

**Example: Venusaur (Grass/Poison)**

| Attack Type | vs Grass | vs Poison | Total | Result |
|-------------|----------|-----------|-------|--------|
| Fire | 2.0 | 1.0 | 2.0 | 2x weak |
| Psychic | 1.0 | 0.5 | 0.5 | Resist |
| Ground | 0.5 | 2.0 | 1.0 | Neutral |
| Ice | 2.0 | 1.0 | 2.0 | 2x weak |
| Flying | 2.0 | 1.0 | 2.0 | 2x weak |

### Speed Calculation Formula

Actual speed value at Level 50:

```
((Base × 2 + IV + EV ÷ 4) × 50 ÷ 100 + 5) × Nature modifier
```

**Settings:**
- Max: IV31, EV252, Nature×1.1
- Quasi-max: IV31, EV252, Nature×1.0
- No investment: IV31, EV0, Nature×1.0

## Using on Chromebook (Crostini)

Works on Chromebook!

### Setup

```bash
# Enable Linux (first time only)
# Settings → Advanced → Developers → Linux development environment → Turn on

# Install required packages
sudo apt update
sudo apt install python3 python3-tk

# Japanese input (optional)
sudo apt install fcitx-mozc
echo 'export GTK_IM_MODULE=fcitx' >> ~/.bashrc
echo 'fcitx-autostart &>/dev/null' >> ~/.bashrc
source ~/.bashrc
```

### Enable Japanese Input

```bash
# Start fcitx
fcitx &

# Toggle with Ctrl + Space
```

## Troubleshooting

### Q: Cannot input Japanese (Linux)

**A:** Install fcitx-mozc and follow the setup instructions above.

### Q: Pokemon data not loading

**A:** Check the following:

1. Are `pData.xml` and `Types.xml` correctly placed?
2. Are the XML files corrupted?
3. Are there error messages in the console?

Valid locations:
- Same directory as the executable
- `data/` subdirectory

### Q: Window doesn't appear

**A:** Verify Tkinter is installed:

```bash
python3 -c "import tkinter"
```

If error occurs, install Tkinter.

## About Original JavaFX Version

Screenshot of the original JavaFX version that this Python port is based on:

![JavaFX Version](javafx_version.gif)

The original Java version was created around 2015.

## License

MIT License

Copyright (c) 2025 YoyogiPinball

This software is free to use, modify, and distribute.  
See [LICENSE](LICENSE) file for details.

## Credits

- **Original JavaFX version**: YoyogiPinball (2015)
- **Python port**: YoyogiPinball (2025)
- **Pokemon data**: Based on [@arik_a_'s blog post](http://arikalog.hateblo.jp/entry/2013/11/17/213111)
- Pokemon is a registered trademark of Nintendo, Creatures Inc., and GAME FREAK inc.

## Contributing

This project is based on Generation 6 data.  
There are no plans to update to newer generations, but the following are welcome:

- 💡 New projects using this code as material
- 🔧 Using and improving the ideas and logic
- 🐛 Bug fixes and improvement PRs

**The best outcome would be you getting so good at battling that you don't need this tool!** 🎮

## Development Background

Originally created for checking type matchups and speed tiers before battles.  
After nearly 10 years since the JavaFX version, I rewrote it in Python.

I'd be happy if someone with similar ideas uses this code as a starting point.

---

⭐ Star this repo if you find it useful!
