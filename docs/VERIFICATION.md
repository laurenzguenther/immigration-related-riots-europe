# Reproduction and file verification

Run `python3 verify.py` before making changes to check the packaged checksums, event totals, death-case reconciliation, origin weights and population-component identifiers. This command uses only Python's standard library.

Install the dependencies in `requirements.txt`, then run `python3 reproduce.py`. The script reads the released data, checks event classifications, and writes nine result files, six figures in both PNG and SVG, and the derived 32-country population table. It runs offline. Supporting source evidence explains the coded inputs; the script does not repeat the historical research.

A clean extraction regenerated all twenty-two output files byte-for-byte identically with Python 3.12.3, NumPy 2.4.3 and Matplotlib 3.10.8 on Linux, with Python socket connections disabled. File verification passed before and after reproduction. Figure rendering can differ across plotting environments and fonts even when numerical results match.

`MANIFEST.json` lists packaged file sizes and SHA-256 hashes. `SHA256SUMS` also covers the manifest. These identify the supplied files; locally generated caches are not part of the package.
