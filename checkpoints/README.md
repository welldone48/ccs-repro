# Main-model checkpoints (CAD-R16)

`cad_r16/seed{42,123,2024}/fold{0..4}_best.pt` are the 15 trained checkpoints
of the proposed CAD-R16 model (CADUNet base=16, completeness + ranking heads,
1.94 M parameters; 7,831,954 bytes each). Split seed is 42; training seeds are
42, 123, and 2024. They reproduce the ISIC 2018 main and seed-replication tables
(Sections 4.1 and 4.2; Supplement S34).

Use them with the released code, for example:

    python all_fine.py --models cad16 --ckpt-pattern "checkpoints/cad_r16/seed42/fold{f}_best.pt"
    python all_fine.py --models cad16 --ckpt-pattern "checkpoints/cad_r16/seed123/fold{f}_best.pt"
    python all_fine.py --models cad16 --ckpt-pattern "checkpoints/cad_r16/seed2024/fold{f}_best.pt"

Verify file integrity with `sha256sum -c SHA256SUMS` from this directory.
Larger baseline checkpoints (ResNet34 U-Net, nnU-Net, TransUNet, SAM/MedSAM)
and the cohort checkpoints are available from the authors on request; their
fine-grid evaluation logs are in `results/grid_audit_logs/`.
