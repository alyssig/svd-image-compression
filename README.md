# how much of a photo can you throw away?

![Original photo and three compressed versions](figures/hero.png)

**At k = 20; my photo has a compression ratio of 15.73 w/ only 8.1% relative error.**

## the question

How much image data can be removed while still preserving recognizable detail? I wanted to compare how well SVD compression works on different types of images.

## the idea

A grayscale (gs) image is a matrix of brightness values; SVD separates the matrix into rank-one components ordered from most to least important.

A = σ₁u₁v₁ᵀ + σ₂u₂v₂ᵀ + ⋯

Keeping only the 1st k components requires k(m + n + 1) values instead of mn; the Eckart-Young theorem states that truncated SVD gives an optimal rank-k approximation.

## results

### 1. storage vs. quality

At k = 20; my photo remains recognizable w/ a compression ratio of 15.73 and a relative error of 8.1%.

![Error vs. compression](figures/error_vs_ratio.png)

### 2. which images the SVD likes

Tilting stripes by just 5 degrees increases the required rank from 1 to 69 at 5% relative error. Simple repeating patterns compress better than random noise.

![Same stripes different angles](figures/angles.png)

## limitations

Low relative error doesnt always mean an image is readable; background pixels can dominate the error even when letters lose their detail; additionally saving fewer numerical values doesn't necessarily mean saving the same proportion of bytes.

## how to run it

Open any notebook in notebooks/ click "Open in Colab" then select Runtime > Run all.

Reusable functions are located in src/compress.py.

Required Python packages are listed in requirements.txt.

## data and references

- Test images: scikit-image (skimage.data) BSD license.
- Personal photograph: Weston K. October 2025.
- C. Eckart and G. Young (1936) the approximation of one matrix by another of lower rank; Psychometrika 1 211-218.

## use of AI tools

Some parts of the project were unfamiliar to me; so I spent a few hours at tutoring in Swearingen; when tutoring wasn't available I turned to ChatGPT for additional help w/ python/explanations/troubleshooting.

## about

Alyssia Gaston

MATH 344L: Applied Linear Algebra Lab

University of South Carolina

Fall 2026
