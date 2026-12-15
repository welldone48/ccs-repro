# Risk-Controlled Selective Segmentation (RCSS)

Reproducibility bundle for the paper **"Risk-Controlled Selective Segmentation
with Size-Conditional Guarantees."**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25141896.svg)](https://doi.org/10.5281/zenodo.25141896)

Latest archived version (v1.4.0): DOI `10.5281/zenodo.25232634`
(https://doi.org/10.5281/zenodo.25232634). The concept DOI above always resolves
to the latest version.

Software Heritage archive of v1.2.0: `swh:1:snp:8d998ce3f1b166f7022db58c70c3b5ffa796d1a3`
(https://archive.softwareheritage.org/swh:1:snp:8d998ce3f1b166f7022db58c70c3b5ffa796d1a3).
Previous snapshot (v1.1.9): `swh:1:snp:1c444af8956b976f90fd53448e33fda6db06cf34`.

The complete bundle is [`repro_repo.zip`](repro_repo.zip) (about 13 MB). It
contains:

- training, threshold-count, CRC, PAC, tail, lesion-level, selective/RCSS,
  adaptive group-set, corruption-stress, and ISIC 2017 code;
- `counts_and_areas.zip` with the saved per-image counts and area arrays, so
  the CRC tables can be regenerated on CPU without training or inference;
- seed-replication logs for HC18/ACDC/BUSI (training seeds 123 and 2024) and
  for the ISIC 2018 conditional-selective RCSS, plus `extra_baselines.py` for
  the plug-in, grid-resolution, and composition-shift checks (Supplement S33);
- a threshold-grid audit (Supplement S34): fine-grid scripts and logs showing
  that the apparent strict-budget collapse of nnU-Net, DeepLabV3, and Swin-T
  U-Net on the 0.01 grid is a resolution artifact, together with fine-grid
  three-seed replication for ISIC 2018 and the BUSI/HC18/ACDC cohorts and a
  296-point dense-grid convergence check;
- a Dockerfile, `requirements.txt`, an MIT license, a data-source list, and
  expected reference values for the main tables.

Outside the zip, the main branch also contains the trained checkpoints:
`checkpoints/cad_r16/seed{42,123,2024}/fold{0..4}_best.pt` (15 main-model CAD-R16
checkpoints, CADUNet base=16 with completeness and ranking, 1.94 M parameters,
7.8 MB each), `checkpoints/baselines/{unet16,attn16,unetpp16}/` (15 baseline
checkpoints), and `checkpoints/cohorts/seed42/{busi,hc18,acdc,deepcrack}/`
(20 cohort UNet checkpoints; excluded from the zip because of file-size limits).
Remaining large baselines and seed-123/2024 cohort checkpoints are available
from the authors on request.

## Quick start

```bash
unzip repro_repo.zip
cd repro_repo
python -m pip install -r requirements.txt
```

See `README.md` inside the bundle for the full command list and
`DATA.md` for the official dataset links. The public datasets are not
redistributed.

## Citation

If you use this code, please cite the paper. A `CITATION.cff` is included in
the bundle.
