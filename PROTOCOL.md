# Prospective custom-permutation preflight diagnostic

Frozen before running the diagnostic, 14 December 2026.

## Question and source boundary

Visual Anagrams (Geng, Park, Owens; CVPR2024, arXiv2311.17919v2) already establishes orthogonality/noise consistency and reports correlated-noise failures. We do not claim a new theorem, novel failure of interpolation, or better generated illusions. We test the released custom `PermuteView` constructor's input boundary and add a bijection preflight application.

Pinned source: dangeng/visual_anagrams at1db2359cab0cb0324ac67026409c5fd8ff27c4c4. Execute the unmodified AST nodes for BaseView, get_inv_perm and PermuteView using real PyTorch and einops on CPU. Only those definitions are loaded, not unrelated imports, jigsaw assets or the diffusion pipeline. `perm_1024` is left at the source default. Both 64 and256constructor arrays are present; only one is varied at a time.

## Frozen census

For each varied resolution64or256, enumerate all4^4maps for the first four entries (each destination0..3), with every remaining entry the identity. This yields512authoredarraybundles. Add eight authored boundary types at each resolution: negative-one, high-index, float-dtype, rank-two, short, long, below-negative-range, empty. Total528bundles. The untouched companion array is identity. IDs and ordering fixed by resolution then lexicographic map; boundary cases follow in the listed order.

These are deliberately constructed diagnostic inputs, not observations of user submissions, released generated permutations, or natural error prevalence. Core four-entry enumeration is exhaustive only within that authored family.

## Measurements and comparison

Record whether the original constructor returns or raises, and the exception class when it raises. Do not inspect uninitialized inverse values or invoke inverse_view on a malformed mapping. For valid permutations only, run actual source view/inverse_view on a three-channel unique sentinel tensor and require exact round trip.

Compare the original constructor boundary to a candidate gate requiring one-dimensional integer arrays of exactsize, in-range indices, each appearing exactlyonce. Validity oracle is a separately implemented Python sorted-list equality with0..N−1. Preserve original source; gate is an external wrapper, not an upstream patch.

For shape-correct in-range integer maps, analyze the gather operator covariance: Cij=1when source indices match, else0. Marginal variances are all1even for duplicates; squared Frobenius covariance error equals sum count*(count−1). Emit only the4×4variableblock covariance for core maps; all other coordinates remainidentity. This is exactoperator arithmetic, not finite sampled noise estimation or a denoising quality test.

## Outcomes, invariants and interpretation

Primary: invalid inputs accepted by originalconstructor versus candidategate, paired per bundle. Controls: all mathematically valid mappings must pass gate and source round trip. Retain original exceptions; do not tune after outcomes. Independently verify every label, covariance term and count from authoredinputs; fresh rerun must reproduce canonicalJSON bytes. No population CI or significance test for this finite census. Passing this contract does not establish linearity/orthogonality of arbitrary viewfunctions or goodillusionquality.

## Failure and reporting rules

Record first technical failures and changes before retrying. Stop on unexpected sourcehash mismatch or invalid uninitialized-memory access. No modeldownload, APIcalls, DeepFloyd license acceptance, GPUgeneration, newgeneratedillusion or humanperception claim. Examples are authored index diagrams, not paperimages. Readiness/advising availability and outreach are separate; no emails sent.
