# SVD Image Compression

**Exploring how much image information can be removed while preserving recognizable detail.**

![Original photo and three rank-reduced reconstructions](figures/hero.png)

A Python and applied linear algebra project comparing truncated singular value decomposition across photographs, repeating patterns, and noise.

## Method

A grayscale image is represented as a matrix of brightness values. Singular value decomposition separates that matrix into ordered components. Retaining the first `k` components produces a rank-`k` approximation.

Storing those factors requires `k(m + n + 1)` numerical values for an `m × n` image, compared with `mn` values for the original matrix. Truncated SVD minimizes the Frobenius-norm approximation error among matrices of rank at most `k`.

## Reported findings

The existing project analysis reports:

- At `k = 20`, the personal photograph has a theoretical numerical-storage ratio of **15.73** and **8.1% relative reconstruction error**.
- Rotating stripes by five degrees increases the reported rank needed for a 5% relative error target from 1 to 69.
- Repeating patterns can require fewer components than random noise.

These are project-reported findings; this documentation update did not rerun the notebooks.

![Relative error versus numerical-storage ratio](figures/error_vs_ratio.png)

![Effect of stripe angle on low-rank reconstruction](figures/angles.png)

## Reusable functions

[`src/compress.py`](src/compress.py) implements:

- `rank_k_approx(A, k)` — reconstruct a matrix using its leading SVD components.
- `storage(m, n, k)` — calculate factor-storage requirements in numerical values.
- `compression_ratio(m, n, k)` — compare original and factor-storage counts.
- `rel_error(A, B)` — measure relative reconstruction error.
- `predicted_error(s, k)` — estimate relative error from discarded singular values.
- `k_for_error(s, target)` — find the first rank meeting a target error.

Use meaningful ranks and nonzero reference matrices. The helpers do not provide comprehensive input validation.

## Run locally

Use Python and Jupyter in a virtual environment:

```sh
python -m pip install -r requirements.txt
python -m pip install jupyterlab
python -m jupyterlab
```

Open the notebooks in sequence:

1. [Image as a matrix](notebooks/01_image_as_matrix.ipynb)
2. [SVD approximation](notebooks/02_svd_approximation.ipynb)
3. [Measuring compression](notebooks/03_measuring_compression.ipynb)
4. [Comparing image types](notebooks/04_which_images.ipynb)
5. [Creating the comparison figure](notebooks/05_hero_figure.ipynb)

The repository includes dependency pins in `requirements.txt`. Environment installation and notebook execution were not repeated for this documentation update.

## Limitations

A numerical-storage ratio is not a measured PNG or JPEG file-size reduction. Low matrix error does not guarantee perceptual quality or readable text; background pixels can dominate the metric. Results depend on image content, orientation, and chosen rank.

## Data and references

- Example images: `scikit-image` / `skimage.data`; review applicable image-specific attribution and usage terms.
- Personal photograph: Weston K., October 2025; see [data attribution](data/README.md).
- C. Eckart and G. Young (1936), “The Approximation of One Matrix by Another of Lower Rank,” *Psychometrika*, 1, 211–218.

## Learning context and assistance

Created for **MATH 344L: Applied Linear Algebra Lab**, University of South Carolina, Fall 2026.

The original project disclosure states that university tutoring and ChatGPT were used for Python explanations and troubleshooting. That disclosure is retained here.

[Alyssia (Gabrielle) Gaston](https://alyssia-gaston.netlify.app/)
