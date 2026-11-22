# Visualization of Algebraic Identities Using Squares and Cubes

A 60-second vertical mathematical motion graphics animation produced with **ManimGX**, explaining the geometric origins and visual proofs of the 8 fundamental algebraic identities using 2D squares (area decomposition) and 3D isometric cubes (volume decomposition).

---

## Deliverables Summary

| File | Description | Target Path |
| :--- | :--- | :--- |
| **`algebraic_identities.py`** | Complete ManimGX scene source code | `04_Algebraic_Identities/algebraic_identities.py` |
| **`AlgebraicIdentities.mp4`** | Final rendered vertical video (1080×1920, 30 FPS, 60.00s) | `04_Algebraic_Identities/AlgebraicIdentities.mp4` |
| **`AlgebraicIdentities.storyboard.png`** | Multi-sheet visual storyboard inspection contact sheets | `04_Algebraic_Identities/AlgebraicIdentities.storyboard.png` |
| **`narration_script.md`** | Synchronized narration script with exact timestamps and visual actions | `04_Algebraic_Identities/narration_script.md` |
| **`README.md`** | Complete documentation and reproduction instructions | `04_Algebraic_Identities/README.md` |

---

## Technical Specifications

- **Orientation:** Vertical 9:16 (YouTube Shorts, Instagram Reels, TikTok)
- **Resolution:** 1080 × 1920 pixels
- **Frame Rate:** 30 FPS
- **Duration:** Exactly 60.00 seconds (1,800 frames)
- **Format:** MP4 (H.264 video encoding)
- **File Size:** ~2.4 MB
- **Animation Engine:** ManimGX (Rust GPU Core)
- **Layout Status:** 0 layout problems across 85 samples (`manimgx inspect` verified)

---

## Color Palette & Design System

- **Background:** Dark Navy / Charcoal (`#0B0F19`)
- **Variable $a$:** Electric Cyan (`#00E5FF`)
- **Variable $b$:** Bright Yellow (`#FACC15`)
- **Variable $c$:** Neon Purple (`#C084FC`)
- **Positive / Assembled Regions:** Emerald Green (`#4ADE80`)
- **Subtracted / Negative Regions:** Coral Red (`#EF4444`)
- **Mathematical Operators:** Bright Orange (`#FB923C`)
- **Accents & Highlights:** Golden Yellow (`#FDE047`)
- **Typography:** Crisp Off-White (`#F1F5F9`) with Slate Borders (`#334155`)

---

## The 8 Visualized Algebraic Identities

### 1. Square of a Sum
$$(a+b)^2 = a^2 + 2ab + b^2$$
- **Geometric Visualization:** A large square of side length $(a+b)$ is partitioned into 4 distinct quadrants: an $a \times a$ square (area $a^2$), two $a \times b$ rectangles (area $2ab$), and a $b \times b$ square (area $b^2$). Their sum forms $(a+b)^2$.

### 2. Square of a Difference
$$(a-b)^2 = a^2 - 2ab + b^2$$
- **Geometric Visualization:** Starting from a full square of area $a^2$, two rectangular strips of area $ab$ are removed. The top-right corner of area $b^2$ was removed twice (in both strips) and must be added back ($+b^2$). The remaining inner square has side $(a-b)$ and area $(a-b)^2$.

### 3. Difference of Two Squares
$$a^2 - b^2 = (a-b)(a+b)$$
- **Geometric Visualization:** Small square $b^2$ is cut out from square $a^2$, leaving an L-shaped region of area $a^2 - b^2$. Cutting the L-shape into pieces $(a-b)\times a$ and $(a-b)\times b$ allows rearranging them into a single rectangle of width $(a+b)$ and height $(a-b)$.

### 4. Cube of a Sum
$$(a+b)^3 = a^3 + 3a^2b + 3ab^2 + b^3$$
- **Geometric Visualization:** An isometric 3D cube of side $(a+b)$ decomposes into 8 smaller rectangular volumes:
  - $1 \times$ cube of volume $a^3$ (Cyan)
  - $3 \times$ flat cuboids of volume $a^2b$ (Emerald Green)
  - $3 \times$ tall rods of volume $ab^2$ (Gold)
  - $1 \times$ small cube of volume $b^3$ (Yellow)
  - Total: $1 + 3 + 3 + 1 = 8$ blocks summing to $(a+b)^3$.

### 5. Cube of a Difference
$$(a-b)^3 = a^3 - 3a^2b + 3ab^2 - b^3$$
- **Geometric Visualization:** Reducing full cube $a^3$ to inner core $(a-b)^3$ via signed volume decomposition: subtract three $a^2b$ boundary slabs, restore the three overlapping $ab^2$ intersection rods, and subtract the corner $b^3$ cube.

### 6. Sum of Cubes
$$a^3 + b^3 = (a+b)(a^2 - ab + b^2)$$
- **Geometric Visualization:** Two separate physical cubes $a^3$ and $b^3$ are combined and algebraically factored into a common height factor $(a+b)$ and cross-sectional base factor $(a^2 - ab + b^2)$.

### 7. Difference of Cubes
$$a^3 - b^3 = (a-b)(a^2 + ab + b^2)$$
- **Geometric Visualization:** Corner cube $b^3$ is extracted from cube $a^3$. The remaining volume naturally partitions into 3 distinct geometric slabs sharing a common thickness $(a-b)$:
  - $(a-b) \times a \times a$
  - $(a-b) \times a \times b$
  - $(a-b) \times b \times b$
  - Factoring out $(a-b)$ yields $(a-b)(a^2 + ab + b^2)$.

### 8. The Three-Variable Identity & Special Case
$$a^3 + b^3 + c^3 - 3abc = (a+b+c)(a^2+b^2+c^2 - ab - bc - ca)$$
- **Geometric Visualization:** Three distinct colored cubes ($a^3$ in Cyan, $b^3$ in Yellow, $c^3$ in Purple) with subtraction of three mixed-volume blocks ($3abc$). Groups into linear factor $(a+b+c)$ and quadratic factor $(a^2+b^2+c^2 - ab - bc - ca)$.
- **Golden Special Case:** Highlights the famous property:
  $$\text{If } a + b + c = 0 \implies a^3 + b^3 + c^3 = 3abc$$

---

## Reproduction Commands

To inspect, check layout, and re-render the animation using the project's virtual environment:

### 1. Inspect Layout and Generate Storyboard
```powershell
.venv\Scripts\python -m manimgx inspect 04_Algebraic_Identities/algebraic_identities.py
```

### 2. Render Final Video
```powershell
.venv\Scripts\python -m manimgx render 04_Algebraic_Identities/algebraic_identities.py -o 04_Algebraic_Identities/AlgebraicIdentities.mp4
```
