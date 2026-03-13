# HW1 Deep Generative Image Modeling

This repository contains the reference implementation for the HW1 assignment on comparing Autoencoders (AE) and Variational Autoencoders (VAE) on the provided eye dataset.

## Environment
- Python 3.10+
- PyTorch 2.1+
- torchvision 0.16+
- numpy
- scipy
- scikit-image
- matplotlib
- tqdm
- pandas

Install the dependencies via:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Dataset Preparation
1. Download `eye.zip` from the link provided in the assignment handout.
2. Extract the archive so that `data.npy` and `label.npy` are located in `data/`.
3. Update the dataset root in the notebook if you place the files elsewhere.

```
GenAI_hw1/
├── data/
│   ├── data.npy
│   └── label.npy
├── HW1.ipynb
├── results/
├── weights/
└── ...
```

## Usage
Open `HW1.ipynb` in Jupyter Lab/Notebook and execute the cells in order. 

- Training artifacts are saved into `weights/`.
- Reconstruction images and evaluation tables are saved into `results/`.
- To rerun the experiments, delete everything inside `weights/` and `results/`

## Reproducibility
Set the `RANDOM_SEED` constant near the top of the notebook to reproduce the reported experiments.

