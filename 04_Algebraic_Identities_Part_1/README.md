# Algebraic Identities — Part 1: Understanding Formulas Through Squares

**Part 1 of a 3-Part Educational Mathematics Short Series**, built using **ManimGX** (`0.1.1`).

This 60-second vertical lesson slows down to build genuine geometric intuition for the three core **2D square identities**—showing *why* each term exists, *where* coefficients come from, and *how* areas combine or cancel.

---

## Deliverables

| File | Purpose |
| :--- | :--- |
| [`algebraic_identities_part1.py`](algebraic_identities_part1.py) | Modular ManimGX Python scene (`AlgebraicIdentitiesPart1`) |
| [`AlgebraicIdentities_Part1.mp4`](AlgebraicIdentities_Part1.mp4) | Rendered MP4 video (1080 × 1920, 30 FPS, 60.00s) |
| [`AlgebraicIdentities_Part1.storyboard.png`](AlgebraicIdentities_Part1.storyboard.png) | Visual inspection storyboard sheets |
| [`narration_script.md`](narration_script.md) | Timestamped narration, subtitles, and visual cue sheet |
| [`README.md`](README.md) | Documentation and reproduction workflow |

---

## Video Specifications

- **Resolution:** 1080 × 1920 (9:16 Vertical — YouTube Shorts / Instagram Reels)
- **Frame Rate:** 30 FPS
- **Duration:** 60.00 seconds (74 plays)
- **Layout Verification:** `manimgx inspect` passed with **0 layout problems across 74 samples**

---

## Identities & Geometric Proofs Covered

### 1. Square of a Sum (`0:05 – 0:25`)
$$(a+b)^2 = a^2 + 2ab + b^2$$
- Constructs an $(a+b) \times (a+b)$ square with labeled dimension braces.
- Subdivides it into four regions: $a^2$, $ab$, $ab$, and $b^2$.
- Explicitly combines the two identical $a \times b$ rectangles ($ab + ab = 2ab$) to prove why the middle coefficient is $2$.

### 2. Square of a Difference (`0:25 – 0:42`)
$$(a-b)^2 = a^2 - 2ab + b^2$$
- Starts with a full $a \times a$ square (area $a^2$).
- Subtracts a top horizontal $a \times b$ strip ($-ab$) and a right vertical $a \times b$ strip ($-ab$).
- Demonstrates **inclusion-exclusion**: the overlapping $b \times b$ top-right corner was subtracted twice, so $+b^2$ must be added back once.
- Labels both dimensions of the remaining green square as $(a - b)$.

### 3. Difference of Two Squares (`0:42 – 0:55`)
$$a^2 - b^2 = (a-b)(a+b)$$
- Starts with square $a^2$ and removes corner square $b^2$, leaving an L-shaped area $a^2 - b^2$.
- Slices the L-shape horizontally into $a(a-b)$ and $b(a-b)$, rotates the $b(a-b)$ strip $90^\circ$ clockwise, and snaps it alongside $a(a-b)$ to form a single rectangle of length $(a+b)$ and width $(a-b)$.

---

## Color Coding

| Element | Color | Hex |
| :--- | :--- | :--- |
| Background | Dark Navy | `#0B0F19` |
| Variable $a$ / $a^2$ | Cyan | `#00E5FF` |
| Variable $b$ / $b^2$ | Yellow | `#FACC15` |
| Positive / Target Regions | Green | `#4ADE80` |
| Subtracted Regions | Red | `#EF4444` |
| Operators ($+, -$) | Orange | `#FB923C` |
| Text & Labels | Crisp White | `#F1F5F9` |
| Secondary Accents | Purple / Slate Grey | `#C084FC` / `#94A3B8` |

---

## Commands to Inspect & Render

Run from the project root (`ManimGX_Projects`):

```powershell
# 1. Inspect layout, timeline, and generate storyboard
.venv\Scripts\python -m manimgx inspect 04_Algebraic_Identities_Part_1/algebraic_identities_part1.py -o 04_Algebraic_Identities_Part_1/AlgebraicIdentities_Part1.storyboard.png

# 2. Render final 1080x1920 30fps MP4 video
.venv\Scripts\python -m manimgx render 04_Algebraic_Identities_Part_1/algebraic_identities_part1.py -o 04_Algebraic_Identities_Part_1/AlgebraicIdentities_Part1.mp4
```
