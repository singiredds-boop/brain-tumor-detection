# Brain Tumor Detection (MRI)

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Category](https://img.shields.io/badge/Category-Deep-Learning-green)
![Difficulty](https://img.shields.io/badge/Difficulty-Advanced-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

## Overview
U-Net segmentation, EfficientNet transfer learning, and Grad-CAM heatmaps on MRI scans.

## Tech Stack
tensorflow,opencv-python,grad-cam,pydicom

## Project Structure
```
brain-tumor-detection/
├── data/               # Raw & processed datasets
├── notebooks/          # Jupyter exploration notebooks
│   └── exploration.ipynb
├── src/                # Source code
│   ├── __init__.py
│   ├── data_loader.py
│   ├── model.py
│   └── evaluate.py
├── tests/              # Unit tests
├── requirements.txt
├── main.py
└── README.md
```

## Quick Start
```bash
git clone https://github.com/singiredds-boop/brain-tumor-detection.git
cd brain-tumor-detection
pip install -r requirements.txt
python main.py
```

## Results
> Run `python main.py` to see model metrics and outputs.

## Contributing
Pull requests are welcome! Please open an issue first to discuss what you'd like to change.

## License
MIT
