# NIT Jalandhar — M.Tech Thesis Formatting & Submission Guidelines

> Compiled from: *1. Thesis Guidelines.pdf*, *2. SAMPLE-FRONT_PAGE.doc*, and *3. SAMPLE-M.E. Thesis.docx*  
> Department of Computer Science and Engineering  
> Dr. B. R. Ambedkar National Institute of Technology, Jalandhar – 144008

---

## 1. General Specifications

| Parameter | Requirement |
|---|---|
| **Paper size** | A4 (210 × 297 mm) |
| **Printing** | Single side only |
| **Font** | Times New Roman, 12 pt throughout body text |
| **Line spacing** | 1.5 throughout the body |
| **Left margin** | 40 mm (extra for binding) |
| **Right / Top / Bottom margin** | 25 mm each |
| **Page numbering** | Bottom-center on every page |
| **Front-matter numbering** | Lowercase Roman numerals (i, ii, iii…) |
| **Body numbering** | Arabic numerals (1, 2, 3…) starting from Chapter 1 |
| **Binding** | Hard-bound, dark-blue or black cover with gold lettering |

---

## 2. Front-Matter Pages (Order & Content)

The following pages appear *before* Chapter 1, in exactly this sequence:

1. **Title Page / Cover Page**
2. **Certificate** — signed by Supervisor(s), Head of Department, and External Examiner
3. **Candidate's Declaration** — includes institute header with logo
4. **Acknowledgement**
5. **Abstract** — followed by 5–10 keywords
6. **List of Publications**
7. **Table of Contents**
8. **List of Figures**
9. **List of Tables**
10. **List of Abbreviations**

### 2.1 Title Page Layout

```
                    [Thesis Title — ALL CAPS, BOLD, 16 pt]

            A DISSERTATION
  SUBMITTED IN PARTIAL FULFILLMENT OF THE REQUIREMENT FOR
              THE AWARD OF THE DEGREE
                       OF

              MASTER OF TECHNOLOGY
                       IN
       COMPUTER SCIENCE AND ENGINEERING

                  SUBMITTED BY
                 [Your Name]
              Roll No. XXXXXXXX

                 SUPERVISED BY
         [Supervisor Name, Designation]

                  [NIT Logo]

   DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING
   DR. B. R. AMBEDKAR NATIONAL INSTITUTE OF TECHNOLOGY
            JALANDHAR – 144008, PUNJAB (INDIA)
                   JULY, 20XX
```

### 2.2 Certificate Page

Must contain:
- Thesis title (in quotes)
- Candidate name and roll number
- Statement that the work is original and not submitted elsewhere
- Signature blocks for:
  - Candidate
  - Supervisor(s)
  - Head of Department
  - External Examiner (filled after viva)
- Viva-voce date (to be filled after examination)

### 2.3 Abstract Guidelines

- Should be **one page** maximum
- Must be self-contained — no references to figures, tables, or chapters
- End with **5–10 Keywords** separated by commas
- Written in **past tense** for work done, **present tense** for conclusions

---

## 3. Body Chapters (Recommended Structure)

| Chapter | Title | Description |
|---|---|---|
| 1 | **Introduction** | Background, motivation, thesis objectives, and structure outline |
| 2 | **Literature Review** | Comprehensive survey of related work, organized thematically |
| 3 | **Problem Statement** | Formal problem definition, need analysis, and approved objectives |
| 4 | **Proposed Methodology** | Detailed system design, algorithms, mathematical formulations |
| 5 | **Implementation and Results** | Experimental setup, dataset, metrics, results, comparisons |
| 6 | **Conclusion and Future Scope** | Summary of contributions, limitations, and future directions |

> **Note:** Additional chapters may be added depending on the scope of the work.  
> For example, "Research Gaps" and "Objectives" may be separate chapters.

---

## 4. Heading Hierarchy & Formatting

### Level 1 — Chapter Title
- Start each chapter on a **new page**
- Format: `Chapter X` on one line, title on the next
- **Bold, Title Case, 14 pt**

### Level 2 — Section (e.g., 1.1, 1.2)
- **Bold, Small Caps, Left-aligned, 12 pt**
- Text begins on a new line below the heading

### Level 3 — Subsection (e.g., 1.1.1)
- **Bold, Small Caps, Left-aligned, 12 pt**
- Text begins on a new line below the heading

### Level 4 — Subsubsection (e.g., 1.1.1.1)
- **Bold, normal text, run-in (inline with paragraph)**
- Followed by a colon and then the text continues on the same line

---

## 5. Figures, Tables, and Equations

### Figures
- Centered on the page
- Caption placed **below** the figure
- Numbering format: `Figure X.Y` (chapter.sequence)
- Referenced in text as `Figure X.Y` (capitalized)

### Tables
- Centered on the page
- Caption placed **above** the table
- Numbering format: `Table X.Y` (chapter.sequence)
- Use `booktabs` style (top-rule, mid-rule, bottom-rule) — avoid vertical lines

### Equations
- Numbered on the right: `(X.Y)` format
- Referenced in text as `Equation (X.Y)` or simply `Eq. (X.Y)`
- Center-aligned

---

## 6. Citations and References

### Citation Style
- **Author-Year (Harvard)** parenthetical style
- In-text: `(Pan et al., 2018)` or `Pan et al. (2018)`
- Use `natbib` package in LaTeX with `\citep{}` and `\citet{}`

### Bibliography Format
- Listed alphabetically by first author's surname
- Use `plainnat` bibliography style (or equivalent)
- Include: Author(s), Year, Title, Journal/Conference, Volume, Pages, DOI/URL
- Title: **References** or **Bibliography**

---

## 7. List of Abbreviations

- Listed alphabetically
- Format: `ABBREVIATION — Full Expansion`
- Use the `acronym` LaTeX package for automatic tracking
- Define the widest abbreviation to set column width

---

## 8. Appendices (if applicable)

- Appear after the Bibliography
- Lettered as Appendix A, Appendix B, etc.
- Each appendix starts on a new page
- Figures/tables in appendices numbered as `Figure A.1`, `Table B.1`, etc.

---

## 9. Publications Page

- Appears at the very end, after Bibliography
- Lists all publications arising from the thesis work
- Format: Author(s), "Title," *Conference/Journal Name*, Year. [Status]
- Status can be: Published, Accepted, Communicated, Submitted, Under Review

---

## 10. Plagiarism & AI-Detection Requirements

- Plagiarism similarity score must be **below 10%** (Turnitin)
- Bibliography should be **excluded** from the similarity check
- The thesis must be written in the candidate's own words
- Direct quotations must use quotation marks with proper citation
- No text manipulation techniques to fool plagiarism detectors

---

## 11. Submission Checklist

- [ ] Hard-bound copy (dark blue/black, gold lettering)
- [ ] Soft copy (PDF, uploaded to institute portal)
- [ ] Turnitin similarity report (under 10%)
- [ ] All pages numbered correctly (Roman for front-matter, Arabic for body)
- [ ] Certificate page signed by all parties
- [ ] Declaration page signed and dated
- [ ] Abstract within one page with keywords
- [ ] All figures and tables numbered and captioned
- [ ] All references cited in the text appear in Bibliography
- [ ] All abbreviations listed in List of Abbreviations
- [ ] Publications page included at the end

---

## 12. LaTeX Package Requirements

For generating a compliant thesis in LaTeX, use these packages:

```latex
\documentclass[12pt, a4paper]{report}
\usepackage[left=40mm, right=25mm, top=25mm, bottom=25mm]{geometry}
\usepackage{times}           % Times New Roman font
\usepackage{setspace}        % 1.5 line spacing
\usepackage{natbib}          % Author-year citations
\usepackage{graphicx}        % Figures
\usepackage{booktabs}        % Professional tables
\usepackage{amsmath}         % Equations
\usepackage{hyperref}        % Clickable links
\usepackage{acronym}         % Abbreviations
\usepackage{tocbibind}       % Add LoT/LoF to ToC
\usepackage{titlesec}        % Custom heading formats
\usepackage{caption}         % Figure/Table captions
\usepackage{longtable}       % Multi-page tables
```

---

*Last updated: May 2026*
