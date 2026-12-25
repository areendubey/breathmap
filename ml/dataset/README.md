# ICBHI dataset ingestion and audit

Download only from the official ICBHI challenge source. Dataset files are stored outside the Git repository.

Official dataset page: https://bhichallenge.med.auth.gr/ICBHI_2017_Challenge

Colab:
```bash
!python ml/dataset/download_icbhi_colab.py --root /content/breathmap_data/ICBHI
!python ml/dataset/audit_icbhi.py /content/breathmap_data/ICBHI/raw --output /content/breathmap_data/audit
```

The audit inventories WAV/TXT pairs, parses cycle annotations, derives the four acoustic annotation categories, and reports subjects, sample rates, channels, durations and inconsistencies. It does not modify recordings or create model splits.

Expected published dataset scale is 920 recordings, 126 subjects and 6,898 annotated cycles; treat these as sanity-check references, not hard-coded assertions. The official source describes heterogeneous recording equipment and variable noise. See the official challenge page before interpreting deviations.
