# Reproduction and file verification

Run `python3 verify.py` to check the packaged hashes, 381 candidate identifiers, 155 included events, 18 attributed deaths, death-case reconciliation, origin weights, target assignments and population components. Install `requirements.txt` and run `python3 reproduce.py` to rebuild the result tables, six PNG/SVG figure pairs and the derived 32-country population table offline.

The tested environment is Python 3.12.3, NumPy 2.4.3, Matplotlib 3.10.8 and Pillow 12.1.1. Figure rendering can differ across plotting environments even when numerical results match. `figures/numeric_validation.json` records figure values, source hashes and output dimensions.

`MANIFEST.json` lists packaged file sizes and SHA-256 hashes. `SHA256SUMS` also covers the manifest. These identify this copy and do not authenticate authorship. Local Python caches are excluded.
