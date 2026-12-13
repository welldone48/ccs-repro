# CCS: Coverage-Controlled Skin Lesion Segmentation

Reproducibility bundle for the paper **"Coverage-Controlled Skin Lesion
Segmentation with Marginal, Size-Conditional, and Lesion-Level Risk
Guarantees."**

The complete bundle is [`repro_repo.zip`](repro_repo.zip) (about 8 MB). It
contains:

- training, threshold-count, CRC, PAC, tail, lesion-level, selective, and
  ISIC 2017 code;
- `counts_and_areas.zip` with the saved per-image counts and area arrays, so
  the CRC tables can be regenerated on CPU without training or inference;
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
