# Risk-Controlled Selective Segmentation (RCSS)

Reproducibility bundle for the paper **"Risk-Controlled Selective Segmentation
with Size-Conditional Guarantees."**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25141896.svg)](https://doi.org/10.5281/zenodo.25141896)

The complete bundle is [`repro_repo.zip`](repro_repo.zip) (about 8.7 MB). It
contains:

- training, threshold-count, CRC, PAC, tail, lesion-level, selective/RCSS,
  adaptive group-set, corruption-stress, and ISIC 2017 code;
- `counts_and_areas.zip` with the saved per-image counts and area arrays, so
  the CRC tables can be regenerated on CPU without training or inference;
- seed-replication logs for HC18/ACDC/BUSI (training seeds 123 and 2024) and
  for the ISIC 2018 conditional-selective RCSS, plus `extra_baselines.py` for
  the plug-in, grid-resolution, and composition-shift checks (Supplement S33);
- a Dockerfile, `requirements.txt`, an MIT license, a data-source list, and
  expected reference values for the main tables.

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
