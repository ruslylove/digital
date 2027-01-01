---
theme: seriph
background: https://cover.sli.dev
transition: fade
layout: cover
title: Lecture 3 - Logic Optimization
routeAlias: lecture_3
---

# Lecture 3: Logic Optimization using Karnaugh Maps

{{ $slidev.configs.subject }}

{{ $slidev.configs.author }}


---
hideInToc: false
---

## Outline

<toc mode="onlySiblings" minDepth="2" columns="2"/>

---

## The Combinational Design Flow

<img src="/figures/lec03/l03_combinational_design_flow.svg" class="mx-auto h-100 p-2" alt="Design flow of a combinational circuit" />

<p class="text-sm text-center">Figure 3-1. Design Flow.</p>

---

## The Need for Optimization

In our design flow, after deriving a Boolean expression from a truth table (e.g., using minterms), the next step is often **optimization**. The goal is to simplify the expression to create a more efficient circuit.

*   **Why Optimize?** A simpler expression means a circuit with fewer gates, which is generally cheaper, faster, and consumes less power.
*   **How?** While algebraic manipulation works, it can be cumbersome and doesn't follow specific rules. The **Karnaugh Map** provides a systematic, graphical method for simplification.

---

## The Map Method (Karnaugh Map)



The Karnaugh map (or K-map) is a graphical method for simplifying Boolean expressions.

*   It's a pictorial representation of a truth table.
*   It provides a simple, straightforward procedure for minimization.
*   It's most practical for functions with up to 6 variables.
*   The map is a diagram made of squares, where **each square represents one minterm** of the function.

The key idea is to leverage the human brain's pattern-recognition ability to simplify expressions.

---

## The Map Method: Four Steps

<img src="/figures/lec03/l03_kmap_method.svg" class="mx-auto h-100" alt="Truth table, Karnaugh map, grouping and simplified expression" />

<p class="text-sm text-center">Figure 3-2. Karnaugh Map Example.</p>

---
layout: two-cols-header
---

## Two-Variable K-Map

A two-variable map contains 2² = 4 squares, one for each possible minterm.

::left::

*   The rows correspond to the variable $x$ ($x'$ for row 0, $x$ for row 1).
*   The columns correspond to the variable $y$ ($y'$ for column 0, $y$ for column 1).
*   To plot a function, you place a $1$ in the square for each minterm that is part of the function.

**Example: $f = xy$**
* This corresponds to minterm $m₃$.

**Example: $f = x + y$**
* This corresponds to $m₁ + m₂ + m₃$.

::right::

<div class="grid grid-cols-2 text-center text-sm">
<div>

**Minterm Layout**
<img src="/figures/lec03/l03_kmap_2var_minterm.svg" class="rounded-lg bg-white p-2" alt="2-variable K-map layout">

</div>
<div>

**Variable Layout**
<img src="/figures/lec03/l03_kmap_2var_variable.svg" class="rounded-lg bg-white p-2" alt="2-variable K-map with variables">

</div>
<div>

**Plot for $f = xy$**
<img src="/figures/lec03/l03_kmap_x_and_y.svg" class="rounded-lg bg-white p-2" alt="K-map for xy">

</div>
<div>

**Plot for $f = x + y$**
<img src="/figures/lec03/l03_kmap_x_or_y.svg" class="rounded-lg bg-white p-2" alt="K-map for x+y">

</div>
</div>

---
layout: two-cols-header
---

## Three-Variable K-Map

A three-variable map contains $2³ = 8$ squares. The columns are arranged in a **Gray code** sequence $(00, 01, 11, 10)$.

:: left ::
*   **Gray Code:** Only one bit changes between adjacent columns. It means adjacent squares represent minterms that differ by only one variable.
*   **Adjacency:** This applies to the "wrap-around" as well (column $10$ is adjacent to $00$).
*   **Simplification:** Two adjacent $1$s can be grouped to eliminate one variable. For example, $m₅$ and $m₇$ are adjacent.
    *   $f = xy'z + xyz$
    *   $f = xz(y' + y)$
    *   $f = xz$

:: right ::

<img src="/figures/lec03/l03_kmap_3var_structure.svg" class="rounded-lg bg-white p-4 mt-4 w-100" alt="3-variable K-map layout">
<p class="text-sm text-center">Figure 3-3. Three-variable K-map structure.</p>

---

## K-Map Simplification: The Rules

The goal is to cover all the $1$s in the map using the largest possible groups of adjacent squares.

1.  **Groups must be rectangular** and contain a number of squares that is a power of 2 (i.e., 1, 2, 4, 8, ...).
2.  **Make groups as large as possible.** A group of four is better than two groups of two.
3.  **Every $1$ must be covered** by at least one group.
4.  **Groups can overlap** if it helps to create a larger group.
5.  **Wrap-around adjacency is allowed.** The leftmost column is adjacent to the rightmost column.
6.  **Use the fewest number of groups possible** to cover all the $1$s.

Each group corresponds to one product term in the simplified expression.

---

## Prime Implicants

<div class="grid grid-cols-5 gap-6">
<div class="col-span-3 text-sm">

When simplifying, we look for **Prime Implicants**.

*   **Implicant:** A product term that covers one or more minterms of the function.
*   **Prime Implicant (PI):** A product term that cannot be combined with any other implicants to form a larger group. It's a maximally-sized group of $1$s.
*   **Essential Minterm:** A minterm that is covered by **only one** prime implicant.
*   **Essential Prime Implicant (EPI):** A prime implicant that covers at least one essential minterm. **All EPIs must be included** in the final simplified expression.

**The Simplification Process:**
1.  Find all Prime Implicants.
2.  Find the essential minterms, and include their Essential Prime Implicants.
3.  Select a minimum number of the remaining Prime Implicants to cover any uncovered $1$s.

</div>
<div class="col-span-2">

<img src="/figures/lec03/l03_kmap_implicants.svg" class="w-full" alt="K-map showing implicant, prime implicant, essential minterm and essential prime implicant" />
<p class="text-sm text-center">Figure 3-4. Implicants on a K-map.</p>

</div>
</div>

---
layout: two-cols-header
---

## Example 1: $F(x,y,z) = Σ(2,3,4,5)$

Let's simplify the function $F(x,y,z) = x'yz' + x'yz + xy'z' + xy'z$.

::left::

1.  **Plot the 1s:** Place $1$s in the squares for minterms 2, 3, 4, and 5.
2.  **Identify Groups:**
    *   We can form a group of two with $m₂$ and $m₃$ ($x'yz'$ and $x'yz$). This simplifies to $x'y$.
    *   We can form another group of two with $m₄$ and $m₅$ ($xy'z'$ and $xy'z$). This simplifies to $xy'$.
3.  **Write the Expression:** The simplified function is the OR of the terms from each group.

<div class="text-center">

$F = x'y + xy'$

</div>

This is the XOR function, $x ⊕ y$.

::right::

<img src="/figures/lec03/l03_kmap_3var_ex1.svg" class="rounded-lg bg-white p-4 w-90 mx-auto" alt="K-map for F(x,y,z) = Σ(2,3,4,5)">
<p class="text-sm text-center">Figure 3-5. K-map from Example 1.</p>

---
layout: two-cols-header
---

## Example 2: $F(x,y,z) = Σm(3,4,6,7)$

Let's simplify this function.

::left::
<div class="text-base">

1.  **Plot the 1s:** Place $1$s for minterms 3, 4, 6, and 7.
2.  **Identify Groups:**
    *   Group $m₃$ and $m₇$ ($x'yz$ and $xyz$). This simplifies to $yz$.
    *   Group $m₄$ and $m₆$ ($xy'z'$ and $xyz'$). This simplifies to $xz'$.
3.  **Write the Expression:** The final simplified expression is:

<div class="text-center">

$F = yz + xz'$

</div>

Note that $m₄$ could also be grouped with $m₅$ if there was a $1$ there, but $m₄$ and $m₆$ is a valid grouping due to wrap-around adjacency.
</div>

::right::

<img src="/figures/lec03/l03_kmap_3var_ex2.svg" class="rounded-lg bg-white p-4 w-100" alt="K-map for F(x,y,z) = Σm(3,4,6,7)">
<p class="text-sm text-center">Figure 3-6. K-map from Example 2.</p>

---
layout: two-cols-header
---

## Example 3: Grouping Four Squares

A group of four adjacent $1s$ eliminates **two** variables.

**Function:** $F(x,y,z) = Σm(0,2,4,6)$

::left::

<div class="text-[15.5px]">

1.  **Plot the 1s:** Place $1$s for minterms 0, 2, 4, and 6.
2.  **Identify Groups:** All four $1$s can be combined into a single large group.
    *   Let's look at the variables for this group:
    *   $x$ is $0$ for $m₀, m₂$ and $1$ for $m₄, m₆$. So, $x$ is eliminated.
    *   $y$ is $0$ for $m₀, m₄$ and $1$ for $m₂, m₆$. So, $y$ is eliminated.
    *   $z$ is $0$ for all four minterms. So, $z'$ remains.
3.  **Write the Expression:** The entire function simplifies to a single term.

<div class="text-center"> 

$F = z'$ 
</div>

</div>

::right::

<img src="/figures/lec03/l03_kmap_3var_ex3.svg" class="rounded-lg bg-white p-4 w-100" alt="K-map for F(x,y,z) = Σm(0,2,4,6)">
<p class="text-sm text-center">Figure 3-7. K-map from Example 3.</p>

---
layout: two-cols-header
---

## Example 4: $F(x,y,z) = Σm(0,2,4,5,6)$

This example shows how groups can overlap.

::left::

<div class="text-base">

1.  **Plot the 1s:** Place $1$s for minterms 0, 2, 4, 5, and 6.
2.  **Identify Groups:**
    *   First, find the largest groups. We can create a group of four with $m₀, m₂, m₄, m₆$. This gives the term $z'$.
    *   The $1$ at $m₅$ is still not covered. We can cover it by making the largest possible group, which is a group of two with $m₄$. This group ($m₄, m₅$) gives the term $xy'$.
3.  **Write the Expression:** The final expression is the sum of the terms from all groups.
<div class="text-center">

$F = z' + xy'$
</div>

Even though $m₄$ is used in two groups, this is allowed and results in the simplest expression.

</div>

::right::

<img src="/figures/lec03/l03_kmap_3var_ex4.svg" class="rounded-lg bg-white p-4 w-100" alt="K-map for F(x,y,z) = Σm(0,2,4,5,6)">
<p class="text-sm text-center">Figure 3-8. K-map from Example 4.</p>

---
layout: two-cols-header
---

## Four-Variable K-Map

A four-variable map contains $2⁴ = 16$ squares. The structure is extended from the 3-variable map, with both rows and columns using a **Gray code** sequence.

:: left ::

*   **Structure:** The map is a 4x4 grid. The rows represent variables $w$ and $x$, and the columns represent $y$ and $z$.
*   **Gray Code:** The $00, 01, 11, 10$ sequence for both axes ensures that any two adjacent squares (horizontally or vertically) differ by only one variable.
*   **Adjacency:** Wrap-around adjacency applies to both rows and columns. The top row is adjacent to the bottom row, and the leftmost column is adjacent to the rightmost column.

:: right ::

<img src="/figures/lec03/l03_kmap_4x4_structure.svg" class="rounded-lg bg-white p-2 mt-2 w-80 mx-auto" alt="4-variable K-map layout">
<p class="text-sm text-center">Figure 3-9. Four-variable K-map structure.</p>


---
layout: two-cols-header
---

## Example 5: 4-Variable Simplification

**Function:** $F(w,x,y,z) = Σ(0,1,2,4,5,6,8,9,12,13,14)$

::left::
<div class="text-sm">

1.  **Plot the 1s:** Place a $1$ in each square corresponding to the function's minterms.
2.  **Identify Groups:** Look for the largest possible groups of 1s.
    *   **Group 1 (Red):** A group of 8 covering the two columns where $y=0$. This group covers $m₀, m₁, m₄, m₅, m₈, m₉, m₁₂, m₁₃$. The term is $\bm{y'}$.
    *   **Group 2 (Green):** A group of 4 using wrap-around adjacency. This covers $m₀, m₂, m₄, m₆$. The term is $\bm{w'z'}$.
    *   **Group 3 (Yellow):** A group of 4 using wrap-around adjacency. This covers $m₄, m₆, m₁₂, m₁₄$. The term is $\bm{xz'}$. 


<div class="p-5">

>Note that all $1$s are covered. The minterms covered by $y'$ are essential. The remaining $1$s ($m₂, m₆, m₁₄$) are covered by the other two groups.

</div>
</div>

::right::
<div class="text-sm">

3.  **Write the Expression:** The simplified function is the sum of the terms for the essential prime implicants.
<div class="text-center">

$F = y' + w'z' + xz'$
</div>

</div>

<img src="/figures/lec03/l03_kmap_4x4_ex5.svg" class="w-60 mx-auto bg-white p-2 rounded-lg" alt="K-map for F(w,x,y,z) = Σ(0,1,2,4,5,6,8,9,12,13,14)">
<p class="text-sm text-center">Figure 3-10. K-map from Example 5.</p>





---
layout: two-cols-header
---

## Example 6: Non-Unique Expressions

Sometimes, a function can have more than one minimal sum-of-products expression.

**Function:** $F(A, B, C, D) = Σ(0,1,2,5,7,8,9,10,13,15)$

::left::
1.  **Plot the 1s:** Plot the minterms on the map.
2.  **Identify Prime Implicants:**
    *   $m₀, m₁, m₈, m₉$ $\rightarrow$ $B'C'$
    *   $m₀, m₂, m₈, m₁₀$ $\rightarrow$ $B'D'$
    *   $m₅, m₇, m₁₃, m₁₅$ $\rightarrow$ $BD$
    *   $m₁, m₅, m₉, m₁₃$ $\rightarrow$ $C'D$
3.  **Find Essential PIs:**
    *   $B'D'$ is essential (covers $m₂$, $m₁₀$).
    *   $BD$ is essential (covers $m₇$, $m₁₅$).

:: right ::
4.  **Cover Remaining 1s:** The remaining $1$s ($m₁, m₉$) can be covered in two ways, leading to two minimal solutions.

<img src="/figures/lec03/l03_kmap_4x4_ex6_1.svg" class="mx-auto w-50 pt-4 p-2 rounded-lg bg-white"/>
<p class="text-sm text-center">Figure 3-11. K-map from Example 6.</p>

---

<div class="grid grid-cols-2 gap-4">

<div>

### Solution 1

Group $m₀,m₁,m₈,m₉$ to get $B'C'$.

$F = BD + B'D' + B'C'$

<img src="/figures/lec03/l03_kmap_4x4_ex6_sol_1.svg" class="rounded-lg bg-white p-4 w-55 mx-auto" alt="K-map solution 1">
<p class="text-sm text-center">Figure 3-12. K-map Solution 1.</p>

</div>
<div>

### Solution 2

Group $m₁,m₅,m₉,m₁₃$ to get $C'D$.

$F = BD + B'D' + C'D$

<img src="/figures/lec03/l03_kmap_4x4_ex6_sol_2.svg" class="rounded-lg bg-white p-4 w-55 mx-auto" alt="K-map solution 1">
<p class="text-sm text-center">Figure 3-13. K-map Solution 2.</p>
</div>
</div>


This shows that multiple minimal forms can exist. The choice between them might depend on other factors like which signals are already available in the circuit.

---
layout: two-cols-header
---

## Don't-Care Conditions

Sometimes, a function's output value for certain input combinations is not specified. These are called **don't-care conditions**.

::left::

*   **Why do they occur?**
    *   The input combination is impossible or will never happen.
    *   The output for that input doesn't matter for the circuit's function.
*   **Example:** A circuit that processes a 4-bit BCD (Binary-Coded Decimal) number. The input combinations for $1010$ through $1111$ are invalid and can be treated as don't-cares.

::right::

*   **How to use them:**
    *   Don't-care minterms are marked with an **X** on the K-map.
    *   You can choose to treat an **X** as a $1$ if it helps you create a larger group of $1$s.
    *   If an **X** does not help you make a larger group, you can treat it as a $0$ and ignore it.
    *   You do **not** need to cover all the X's.

The goal is to strategically use don't-cares to achieve the simplest possible expression.

---

### Example: $F(w,x,y,z) = Σm(1,3,7,11,15) + d(0,2,5)$

The $1$s must be covered. The $X$s are optional.

<div class="grid grid-cols-2 gap-4 text-base">

<div>

**Solution 1:** Group $m(3,7,11,15)$ to get $yz$. Then group $m(1,3,5,7)$ to get $w'z$.

$F = yz + w'z$

**Solution 2:** Group $m(3,7,11,15)$ to get $yz$. Then group $m(0,1,2,3)$ to get $w'x'$.

$F = yz + w'x'$

</div>

<div>

<img src="/figures/lec03/l03_kmap_dontcare.svg" class="rounded-lg bg-white p-5 mx-auto w-full" alt="K-map with Don't Cares">
<p class="text-sm text-center">Figure 3-14. Don't Care condition K-map.</p>

</div>

</div>

---
layout: two-cols-header
---

## Five and Six-Variable K-Maps

For functions with more than four variables, the K-map method becomes more complex but is still manageable.

::left::

### Five-Variable Map $(a, b, c, d, e)$

*   A 5-variable map consists of **two** 4-variable maps.
*   One map is for the first variable being $0$ ($a=0$), and the other is for it being $1$ ($a=1$).
*   The maps are imagined to be stacked on top of each other.
*   **Adjacency:** Squares are adjacent if they are adjacent in one of the 4-variable maps, OR if they are in the same position but on different maps.
*   This means you can form groups of $1$s between the two maps.

:: right ::

**Example:** A group of 4 $1$s in the same position on both maps (e.g., $m₀, m₁₆$ and $m₁, m₁₇$) would eliminate the variable $a$ and $e$.

<img src="/figures/lec03/l03_kmap_5var.svg" class="rounded-lg bg-white p-4 w-100"/>
<p class="text-sm text-center">Figure 3-15. Five-variable K-map.</p>

---
layout: two-cols-header
---

### Six-Variable Map $(a, b, c, d, e, f)$
:: left ::
*   A 6-variable map consists of **four** 4-variable maps.
*   The maps are arranged in a 2x2 grid, corresponding to the first two variables (e.g., $ab=00, 01, 11, 10$).
*   **Adjacency:** Adjacency applies within each map and between adjacent maps in the 2x2 grid (including wrap-around).

**Complexity:**
*   Visualizing adjacencies in 3D (for 5 variables) or 4D (for 6 variables) becomes very difficult.
*   For more than 6 variables, tabular methods like the **Quine-McCluskey algorithm** are preferred as they are more systematic and can be automated.

:: right ::

<img src="/figures/lec03/l03_kmap_6var.svg" class="rounded-lg bg-white p-4 w-95 mx-auto" alt="6-variable K-map layout">
<p class="text-sm text-center">Figure 3-16. Six-variable K-map.</p>

---


## Product-of-Sums (POS) Simplification

K-maps can also be used to find a minimal Product-of-Sums expression. The key is to **group the 0s** instead of the 1s.

<div class="grid grid-cols-2 gap-2">

<div>

### Method 1: Simplify F' then apply De Morgan's
1.  On the K-map, group the **0s** to find the minimal SOP expression for the complement function, $F'$.
2.  Apply De Morgan's theorem to the result to find $F$.
    *   $F = (F')'$

**Example:** If $F' = AB + C'D$, then:
$F = (AB + C'D)' = (AB)' · (C'D)' = (A'+B') · (C+D')$
</div>
<div>

### Method 2: Direct POS from grouping 0s
1.  Group the **0s** on the map.
2.  For each group, write a **sum term** (maxterm) using the following rules (dual of SOP):
    *   If a variable is **0** in the group, use its **true** form.
    *   If a variable is **1** in the group, use its **complemented** form (e.g., $A'$).
    *   If a variable changes within the group, it is eliminated.
3.  The final expression is the **product (AND)** of all the sum terms.
</div>
</div>

---
layout: two-cols-header
---

### Example: $F(A, B, C, D) = Σm(0,1,2,5,8,9,10)$

Let's find the POS form by grouping the $0$s ($m₃, m₄, m₆, m₇, m₁₁, m₁₂, m₁₃, m₁₄, m₁₅$).
:: left ::
1.  **Group the 0s:**
    *   **Group 1 (Red):** $m₁₂, m₁₃, m₁₄, m₁₅$ $\rightarrow$ $A=1$, $B=1$. This gives the sum term $(A' + B')$.
    *   **Group 2 (Green):** $m₃, m₇, m₁₁, m₁₅$ $\rightarrow$ $C=1$, $D=1$. This gives the sum term $(C' + D')$.
    *   **Group 3 (Yellow):** $m₄, m₆, m₁₂, m₁₄$ $\rightarrow$ $B=1$, $D=0$. This gives the sum term $(B' + D)$.

2.  **Write the Expression:**

$F = (A' + B') · (C' + D') · (B' + D)$

:: right ::
<img src="/figures/lec03/l03_kmap_pos.svg" class="rounded-lg bg-white p-4 w-80 mx-auto" alt="K-map for POS Simplification">
<p class="text-sm text-center">Figure 3-17. POS Simplification graph.</p>

---
layout: two-cols-header
---

## NAND and NOR as Universal Gates

NAND and NOR gates are known as **universal gates** because any other logic gate (AND, OR, NOT) can be created from them. This means any digital circuit can be built using only NAND gates or only NOR gates.

::left::

### NAND Implementation



**NOT**
<img src="/figures/lec03/l03_nand_as_not.svg" class="rounded-lg bg-white p-2 w-60" alt="NOT from NAND">

**AND**
<img src="/figures/lec03/l03_nand_as_and.svg" class="rounded-lg bg-white p-2 w-70" alt="AND from NAND">

**OR**
<img src="/figures/lec03/l03_nand_as_or.svg" class="rounded-lg bg-white p-2 w-80" alt="OR from NAND">



::right::

### NOR Implementation


**NOT**
<img src="/figures/lec03/l03_nor_as_not.svg" class="rounded-lg bg-white p-2 w-60" alt="NOT from NOR">

**OR**
<img src="/figures/lec03/l03_nor_as_or.svg" class="rounded-lg bg-white p-2 w-70" alt="OR from NOR">

**AND**
<img src="/figures/lec03/l03_nor_as_and.svg" class="rounded-lg bg-white p-2 w-80" alt="AND from NOR">



---


## Two-Level NAND-NAND Implementation (SOP)

A minimal Sum-of-Products (SOP) expression, typically implemented with AND gates feeding an OR gate, can be directly converted to a two-level **NAND-NAND** circuit.

<div class="grid grid-cols-7 gap-6">
<div class="col-span-4">

1.  Start with the SOP expression: $F = AB + CD + E$
2.  Apply **De Morgan's** theorem twice (double complement):
    - $F = (F')'$
    - $F = ((AB + CD + E)')'$
    - $F = ((AB)' · (CD)' · E')'$
3.  This final form maps directly to a NAND-NAND structure.
    *   The first level of NAND gates creates the product terms $((AB)', (CD)', E')$.
    *   The second level NAND gate sums them up.

This is a very common and efficient way to implement logic from a K-map.
</div>
<div class="col-span-3">

<img src="/figures/lec03/l03_two_level_sop.svg" class="rounded-lg bg-white w-75 p-1" alt="AND-OR circuit">
<p class="text-sm text-center">Figure 3-18. AND-OR Circuit.</p>

<img src="/figures/lec03/l03_two_level_sop_nand.svg" class="rounded-lg bg-white w-75 p-1" alt="NAND-NAND circuit">
<p class="text-sm text-center">Figure 3-19. NAND-NAND Circuit.</p>

</div>
</div>


---


## Two-Level NOR-NOR Implementation (POS)

Similarly, a minimal Product-of-Sums (POS) expression, typically implemented with OR gates feeding an AND gate, can be directly converted to a two-level **NOR-NOR** circuit.

<div class="grid grid-cols-7 gap-4">
<div class="col-span-4">

1.  Start with the POS expression: $F = (A+B) · (C+D) · E$
2.  Apply De Morgan's theorem twice:
    - $F = (F')'$
    - $F = (((A+B) · (C+D) · E)')'$
    - $F = ((A+B)' + (C+D)' + E')'$
3.  This final form maps directly to a NOR-NOR structure.
    *   The first level of NOR gates creates the sum terms.
    *   The second level NOR gate products them.

This is the standard implementation method when starting from a POS expression (grouping the 0s in a K-map).

</div>
<div class="col-span-3">

<img src="/figures/lec03/l03_two_level_pos.svg" class="rounded-lg bg-white w-80 p-1" alt="OR-AND circuit">
<p class="text-sm text-center">Figure 3-20. OR-AND Circuit.</p>

<img src="/figures/lec03/l03_two_level_pos_nor.svg" class="rounded-lg bg-white w-80 p-1" alt="NOR-NOR circuit">
<p class="text-sm text-center">Figure 3-21. NOR-NOR Circuit.</p>

</div>
</div>
---
layout: two-cols-header
---

## Exclusive-OR (XOR) and XNOR

The XOR and XNOR functions are fundamental in arithmetic and comparison circuits.

::left::

### Exclusive-OR (XOR)
*   The output is $1$ only if the inputs are **different**.
*   Expression: $x ⊕ y = x'y + xy'$
*   It is an **odd function**: output is $1$ if an odd number of inputs are $1$.

### Exclusive-NOR (XNOR)
*   The output is $1$ only if the inputs are the **same**.
*   Expression: $(x ⊕ y)' = xy + x'y'$
*   It is an **even function**: output is $1$ if an even number of inputs are $1$.

::right::

### Properties
*   **Commutative:** $A ⊕ B = B ⊕ A$
*   **Associative:** $(A ⊕ B) ⊕ C = A ⊕ (B ⊕ C)$
<br>
<br>

### Identities
*   $x ⊕ 0 = x$
*   $x ⊕ 1 = x'$
*   $x ⊕ x = 0$
*   $x ⊕ x' = 1$

---

### Logic Symbols & Truth Tables

<div class="grid grid-cols-2 gap-4 pt-4">

<div>

**XOR Gate**
<img src="/figures/lec03/l03_xor_symbol.svg" class="rounded-lg bg-white p-4 w-100" alt="XOR Gate Symbol">
<p class="text-sm text-center">Figure 3-22. XOR Symbol.</p>

</div>
<div>

**XNOR Gate**
<img src="/figures/lec03/l03_xnor_symbol.svg" class="rounded-lg bg-white p-4 w-100" alt="XNOR Gate Symbol">
<p class="text-sm text-center">Figure 3-23. XNOR Symbol.</p>

</div>
</div>

---
layout: two-cols-header
---

## Odd and Even Functions (3-Variable)

The checkerboard pattern of XOR/XNOR functions is easy to spot on a K-map.

::left::

### Odd Function (XOR)
$F = A ⊕ B ⊕ C = Σm(1,2,4,7)$

<img src="/figures/lec03/l03_kmap_odd.svg" class="rounded-lg bg-white p-4 w-50 mx-auto" alt="3-variable XOR K-map">

**Logic Diagram**
<img src="/figures/lec03/l03_logic_odd.svg" class="rounded-lg bg-white p-4 w-80 mx-auto" alt="3-input XOR gate">
<p class="text-sm text-center">Figure 3-24. Odd Function Logic.</p>

::right::

### Even Function (XNOR)
$F = (A ⊕ B ⊕ C)' = Σm(0,3,5,6)$

<img src="/figures/lec03/l03_kmap_even.svg" class="rounded-lg bg-white p-4 w-50 mx-auto" alt="3-variable XNOR K-map">

**Logic Diagram**
<img src="/figures/lec03/l03_logic_even.svg" class="rounded-lg bg-white p-4 w-80 mx-auto" alt="3-input XNOR gate">
<p class="text-sm text-center">Figure 3-25. Even Function Logic.</p>

---


## Application: Parity Generation and Checking

XOR gates are ideal for error detection circuits. **Parity** is an extra bit added to a binary message to ensure the total number of $1$s is either even (even parity) or odd (odd parity).

<img src="/figures/lec03/l03_parity_system.svg" class="rounded-lg bg-white w-180 mx-auto mt-2" alt="Even parity example: noise flips one bit and the checker detects the error">
<p class="text-sm text-center !m-0">Figure 3-26. Parity System.</p>

---
layout: two-cols
---

### Even Parity Generator

<div class="pr-4 text-sm">

This circuit generates a parity bit $P$ for a 3-bit message ($x,y,z$). The output $P$ is chosen so that the total number of $1$s in the 4-bit message $(x,y,z,P)$ is even.

- $P = x ⊕ y ⊕ z$

<img src="/figures/lec03/l03_logic_parity_generator.svg" class="rounded-lg bg-white py-8 w-full mx-auto" alt="3-bit even parity generator">
<p class="text-sm text-center">Figure 3-27. Parity Generator.</p>

</div>

:: right ::

### Even Parity Checker
<div class="pr-4 text-sm">

This circuit checks a 4-bit message $(x,y,z,P)$ for errors. If the number of $1$s is even, the output $C$ (Check) is $0$. If the number of $1$s is odd, $C$ is $1$, indicating an error.

- $C = x ⊕ y ⊕ z ⊕ P$

<img src="/figures/lec03/l03_logic_parity_checker.svg" class="rounded-lg bg-white py-6 w-full mx-auto" alt="4-bit even parity checker">
<p class="text-sm text-center">Figure 3-28. Parity Checker.</p>

</div>

<a href="https://circuitverse.org/simulator/embed/parity-checker-77179d3f-6da0-45d6-bb0a-e72009a519d4?theme=&display_title=false&clock_time=true&fullscreen=true&zoom_in_out=true" target="_blank" class="absolute top-10 right-5">
  <img src="/figures/lec03/l03_circuitverse.svg" class="w-30" />
</a>

---


### VHDL Implementation



<div class="grid grid-cols-2 gap-4">
<div>

**Parity Genertor**
```vhdl {*}{maxHeight:'400px',lines:'true'}
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;

entity parity_generator is
    Port ( 
        x : in  STD_LOGIC;
        y : in  STD_LOGIC;
        z : in  STD_LOGIC;
        p_even : out  STD_LOGIC -- Output for Even Parity scheme
    );
end parity_generator;

architecture Behavioral of parity_generator is
begin

    -- Even Parity Logic: P = x XOR y XOR z
    -- If the number of 1s in input is odd, P becomes 1 (making total 1s even).
    p_even <= x XOR y XOR z;

end Behavioral;
```
</div>
<div>

**Parity Checker**
```vhdl {*}{maxHeight:'380px',lines:'true'}
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;

entity parity_checker is
    Port ( 
        x : in  STD_LOGIC;
        y : in  STD_LOGIC;
        z : in  STD_LOGIC;
        p_in : in  STD_LOGIC; -- The received parity bit
        err : out  STD_LOGIC -- 0 = No Error, 1 = Error Detected
    );
end parity_checker;

architecture Behavioral of parity_checker is
begin

    -- Checker Logic: C = x XOR y XOR z XOR P
    -- Checks if the total number of 1s (data + parity) is Even.
    err <= x XOR y XOR z XOR p_in;

end Behavioral;
```
</div>

</div>
---
layout: two-cols-header
---

## Chapter 3 Summary

This chapter introduced powerful graphical and procedural methods for logic optimization.

::left::

### Core Concepts & Methods
<div class="text-base pr-4">

*   **Karnaugh Maps:** A graphical method to simplify Boolean expressions by visually grouping adjacent minterms ($1$s) or maxterms ($0$s).
*   **Grouping Rules:** Create the largest possible rectangular groups of $1$s or $0$s (in powers of 2), using wrap-around and overlapping to minimize terms.
*   **Prime Implicants:** The goal is to cover all required terms using a minimal set of Essential Prime Implicants.
*   **Don't-Cares (X):** Used as wildcards (either $1$ or $0$) to help form even larger groups, leading to simpler expressions.
</div>

::right::

### Implementation Strategies
<div class="text-base pr-4">

*   **SOP & POS:** K-maps can produce minimal Sum-of-Products (by grouping $1$s) or Product-of-Sums (by grouping $0$s).
*   **Universal Gates:** Any logic function can be implemented using only **NAND** gates or only **NOR** gates.
*   **Two-Level Logic:** SOP expressions map to AND-OR or NAND-NAND circuits, while POS expressions map to OR-AND or NOR-NOR circuits.
*   **XOR/XNOR:** Special functions with distinct checkerboard patterns on K-maps, useful for parity, comparators, and arithmetic circuits.

</div>
---
layout: section
---

## Lecture 3 Exercises


---

### Exercise 3-1: 3-Variable Function Simplification (SOP)

Simplify the following Boolean function using a 3-variable Karnaugh Map.

$F(A,B,C) = \Sigma m(0,2,3,4,6)$

1.  **Truth Table:** Construct the truth table for the function.
2.  **K-Map:** Draw the 3-variable K-map and plot the $1$s.
3.  **Simplification (SOP):** Group the $1$s to find the minimal Sum-of-Products (SOP) expression. Clearly indicate your groupings.
4.  **Logic Circuit:** Draw the logic circuit diagram for your simplified SOP expression using basic gates (AND, OR, NOT).

---

### Exercise 3-2: 4-Variable Function with Don't Cares (SOP)

Simplify the following Boolean function using a 4-variable Karnaugh Map, taking advantage of don't-care conditions.

$F(w,x,y,z) = \Sigma m(0,1,2,7,8,9,10,15)$ +
$d(w,x,y,z) = \Sigma d(5,13)$

1.  **K-Map:** Draw the 4-variable K-map and plot the $1$s and $X$s (don't-cares).
2.  **Simplification (SOP):** Group the $1$s (using $X$s strategically) to find the minimal Sum-of-Products (SOP) expression. Clearly indicate your groupings and which $X$s were treated as $1$s.
3.  **Logic Circuit:** Draw the logic circuit diagram for your simplified SOP expression.

---

### Exercise 3-3: 3-Variable Function Simplification (POS)

Simplify the following Boolean function using a 3-variable Karnaugh Map to obtain a minimal **Product-of-Sums (POS)** expression.

$F(x,y,z) = \Sigma m(0,1,2,5,7)$

1.  **K-Map:** Draw the 3-variable K-map and plot the $0$s (implied from the minterms not listed).
2.  **Simplification (POS):** Group the $0$s to find the minimal Product-of-Sums (POS) expression. Clearly indicate your groupings.
3.  **Logic Circuit (NOR-NOR):** Draw the two-level NOR-NOR logic circuit for your simplified POS expression.

---
layout: two-cols
---

### Exercise 3-4: Advanced Logic Design Challenge

Design a 4-input combinational circuit with inputs $A$, $B$, $C$, and $D$. The circuit has two outputs, $F$ and $G$.

*   Output $F$ is $1$ only when the binary input $(A,B,C,D)$ represents a prime number. (Note: 0 and 1 are not prime numbers).
*   Output $G$ is $1$ only when the number of $1$s in the input is even (even parity).

For any input that is not a valid BCD (Binary Coded Decimal) number (i.e., inputs 10-15), the outputs are don't-cares.

:: right ::

1.  **Truth Table:** Construct a single truth table for both outputs $F$ and $G$. Include columns for minterms, inputs, and both outputs.
2.  **K-Map Simplification (SOP & POS):**
    *   For output $F$, find the minimal Sum-of-Products (SOP) expression.
    *   For output $G$, find the minimal Product-of-Sums (POS) expression.
    *   Clearly show your K-maps and groupings.
3.  **Implementation:**
    *   Draw the logic circuit for the simplified SOP expression of $F$ using only **NAND** gates.
    *   Draw the logic circuit for the simplified POS expression of $G$ using only **NOR** gates.

