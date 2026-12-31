<div align="center">

# Image to ASCII Art Converter

**Turn any image into crisp, aspect-ratio-corrected ASCII art right in your terminal.**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pillow](https://img.shields.io/badge/Pillow-12.1%2B-4B8BBE?style=for-the-badge)
![Interface](https://img.shields.io/badge/Interface-CLI-2EA44F?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-2EA44F?style=for-the-badge)

[Features](#features) • [Screenshots](#screenshots) • [Installation](#installation) • [Usage](#usage) • [Architecture](#architecture) • [Troubleshooting](#troubleshooting) • [License](#license)

</div>

---

## Overview

**Image to ASCII Art Converter** is a lightweight Python command-line utility built with [Pillow](https://python-pillow.org/). It reads an image, corrects for terminal character proportions, converts pixel luminance into a 16-level ASCII gradient, and renders the result directly to stdout in an interactive loop.

## Features

- **Wide Format Support** — Works with any image format supported by Pillow (PNG, JPEG, BMP, GIF, WebP, and more).
- **Terminal Aspect-Ratio Correction** — Automatically scales height by `0.5` so output looks proportional in monospace fonts rather than vertically stretched.
- **Customizable Resolution** — Specify any integer output width, or press `Enter` to use the built-in default of `100` characters.
- **16-Step Luminance Ramp** — Maps 8-bit grayscale values (`0–255`) onto `" .,:;i1tfLCG08@#"` for clean contrast from light to dark.
- **Continuous Interactive Session** — Convert multiple images back-to-back without restarting the script.
- **Graceful Input Handling** — Catches invalid integer widths (`ValueError`) and missing file paths (`FileNotFoundError`) without crashing.

---

## Screenshots

| Terminal Output (`assets/img1.jpg`) | Interactive Loop Prompt | Character Portrait (`assets/img4.jpg`) |
| :---: | :---: | :---: |
| ![ASCII Art Output 1](screenshots/img1.png) | ![ASCII Art Output 2](screenshots/img2.png) | ![ASCII Art Output 3](screenshots/img3.png) |

---

## Prerequisites

- **Python 3.x**
- **Pillow `12.1+`** (required for `Image.get_flattened_data()`)

## Installation

1. Clone the repository and navigate into the project directory:

```bash
git clone https://github.com/pushkarchalukya-23/Image-To-Ascii-Art.git
cd Image-To-Ascii-Art
```

2. Install Pillow:

```bash
pip install "pillow>=12.1"
```

---

## Usage

Run the script from your terminal:

```bash
python ascii_image.py
```

### Interactive Prompts

| Prompt | Description | Default |
| :--- | :--- | :--- |
| `Enter an Image Path :` | Path to the source image file | — *(required)* |
| `Enter Width of Ascii Art (default 100) :` | Output width in characters | `100` |
| `Convert Another Image ? (y/n) :` | Enter `y` to convert another image, or any other key to exit | — |

### Example Session

```text
Enter an Image Path : ./samples/logo.png
Enter Width of Ascii Art (default 100) : 60
Image resized
Converted to grayscale
                                                            
                      .,:;i1111i;:,.                        
                  .:1tLCG08@@@@@@80GCLt1:.                  
                .;fG8@@@@@@@@@@@@@@@@@@8Gf;.                
               .iC8@@@@@@@@@@@@@@@@@@@@@@8Ci.               
               :L@@@@@@@@@@@@@@@@@@@@@@@@@@L:               
                ;fG8@@@@@@@@@@@@@@@@@@@@8Gf;                
                  .:1tLCG08@@@@@@80GCLt1:.                  
                      .,:;i1111i;:,.                        
                                                            
Convert Another Image ? (y/n) : n
```

---

## Architecture

The conversion pipeline is broken into four focused functions orchestrated by `main()`:

| Stage | Function | Responsibility |
| :--- | :--- | :--- |
| **1. Resize** | `imageresize(image, new_width=100)` | Computes `new_height = int((height / width) * new_width * 0.5)` and resizes the image. |
| **2. Grayscale** | `grayconvert(image)` | Converts the image to 8-bit luminance (`"L"` mode). |
| **3. Map Pixels** | `pixelstoascii(image)` | Reads flattened pixel data and maps each `0–255` intensity to `" .,:;i1tfLCG08@#"`. |
| **4. Render** | `showart(asciilettersdata, new_height, new_width)` | Splits the character stream into rows of `new_width` and prints the result. |

---

## Troubleshooting

- **`File can't be found on <path>`**: Verify the image path is correct and accessible from your current working directory. Quotes around paths are not stripped automatically, so enter the raw path.
- **`Enter a valid integer as a width!`**: Ensure the width is a whole number (e.g., `80`) or leave it blank to use `100`.
- **`AttributeError: 'Image' object has no attribute 'get_flattened_data'`**: Upgrade Pillow to `12.1` or newer (`pip install --upgrade pillow`).

---

## License

This project is licensed under the [MIT License](LICENSE).
