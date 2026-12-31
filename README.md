# Shuffle Check

[Study website](https://harsh23kashyap.github.io/shuffle-check/)

A custom-view preflight companion to **Visual Anagrams** (Geng, Park and Owens; CVPR 2024). Select a four-entry map inside a full 64² or 256² array, inspect pixel reuse and covariance, review boundary cases, and download the saved source outcome with a note.

## Research result

We froze 528 authored input bundles: 512 core maps plus 16 boundary cases. The released `PermuteView` constructor returns for 466 of 480 malformed bundles. The external bijection gate rejects all 480 while retaining all 48 valid controls, whose actual source round trips are exact. Every marginal variance is 1 in all 512 core maps; 464 still have nonidentity covariance.

These are deliberately authored inputs, not real submissions or estimates of error prevalence. The original constructor assumes that caller arrays are genuine permutations. This tests an external input contract; it does not show that the paper’s generated permutations are wrong. The paper already establishes orthogonality and reports correlated-noise failures. No new theorem, diffusion sample, illusion-quality gain or human study is claimed.

## Reproduce

Python 3.14 and Node 24 were used locally. This is a definition-level CPU diagnostic; the full pipeline is not run.

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.lock.txt
python acquire.py
python verify_release.py
python -m http.server 4651 --directory site
```

The lock records the actual environment, including PyTorch 2.15.0, einops 0.8.2 and NumPy 2.5.5. `acquire.py` fetches hash-pinned source files, not model weights. `verify_release.py` checks source, science and website hashes, independently checks labels and exact covariance, then runs a fresh isolated reproduction. Both result files must match byte for byte. The check also covers all 512 browser mappings and the complete study projection.

Use `preflight.checked_view(perm64, perm256)` to validate both caller arrays before constructing a source view. Its application check verifies that all 480 malformed bundles stop before the factory is called and all 48 valid controls are forwarded. This wrapper is an application addition after the frozen study; it does not change the study results.

## Source execution and extension

Source: [dangeng/visual_anagrams](https://github.com/dangeng/visual_anagrams/tree/1db2359cab0cb0324ac67026409c5fd8ff27c4c4), pinned at `1db2359cab0cb0324ac67026409c5fd8ff27c4c4`.

The unchanged AST definitions for `BaseView`, `get_inv_perm` and `PermuteView` execute using real PyTorch and einops on CPU. Unrelated imports and diffusion generation are not run. Each case changes one constructor array; the companion resolution stays the identity. The 1024 array uses the source default. Malformed inverse memory is never read or invoked. Only valid controls undergo round-trip tests.

The added gate checks one-dimensional integer shape, range and uniqueness. A separate sorted-list oracle labels validity. Exact gather covariance is 1 when two outputs read the same input. Only the four-by-four variable block is displayed. The application covers the frozen family; it does not certify arbitrary uploads or view functions.

## Reading and provenance

[Visual Anagrams, version 2](https://arxiv.org/abs/2311.17919v2): all 1,390 readable extracted lines were read, including appendices, references and captions. The raw PDF and text extraction are retained privately. The readable copy removes embedded LaTeXiT metadata and excessive spaces. Complete selected source classes, the inversion utility file, README and MIT license were read; the entire repository was not read.

`PROTOCOL.md` was committed before execution, and the runner and checker preceded outcomes. The first checker compared a JSON list with a tuple and failed. That failure and the first-result hashes are preserved. Correcting the checker did not alter results. `FROZEN.json` seals the checked artifacts.

Source © 2023 Daniel Geng, MIT; the full license is retained in `third_party/`. Paper credit: Daniel Geng, Inbum Park and Andrew Owens. The gate, census and interface are independent additions. Paper images, models and PDFs are not redistributed. No endorsement is implied.

The native desktop and phone checks are recorded in campaign QA. Semantic controls and reduced-motion handling do not establish a spoken-reader audit or OS preference testing. No outreach was sent.
