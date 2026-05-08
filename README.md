# wxPython Calculator

A simple graphical calculator built with Python and wxPython.

## Features
- Basic arithmetic operations: Addition, Subtraction, Multiplication, Division.
- Graphical User Interface (GUI).
- Automated Windows Executable (.exe) build via GitHub Actions.

## Running Locally

### Prerequisites
- Python 3.x
- wxPython

### Installation
```bash
pip install -r requirements.txt
```

### Usage
```bash
python calculator.py
```

## Automated Builds
This repository is configured with GitHub Actions to automatically build a Windows executable.
To trigger a build and create a release:
1. Push your code to GitHub.
2. Tag a version (e.g., `v1.0.0`).
3. Push the tag.

The resulting `.exe` will be available in the **Releases** section of your GitHub repository.
