# Conference Submission & Diagram Guide

Based on the 5 conferences you shared, I've analysed their requirements, created separate folders for each, and tailored the paper's abstract and keywords so that they perfectly fit each conference's respective theme. 

## 1. Conference Variations & Folders Setup

All separate folders have been successfully created inside `c:\Users\ashut\Documents\Research_Work`. These folders contain a copy of your LaTeX codebase with specialized adjustments:

| Conference | Folder Name | Theme Focus / Adjustments | Format Guidelines |
| :--- | :--- | :--- | :--- |
| **Icondeepcom 2026** *(Chennai)* | `Paper_Icondeepcom2026` | Emphasised **Green Computing** and **Energy-efficient AI** due to the low 3.4M parameter count of MobileNetV3. | **Springer CCIS** (Single column, ~12-15 pages). *Note: Although the LaTeX code is currently IEEE format, the abstract and keywords are fully ready. If accepted, you will just replace `\documentclass{IEEEtran}` with `\documentclass{llncs}`.* |
| **ICCTMGT 2027** *(Bangalore)* | `Paper_ICCTMGT` | Emphasised **Intelligent Computing** and **Edge AI**. | **IEEE Format** (Standard 6 pages double column). Already natively supported by your code. |
| **ICSEMT 2026** *(Jalandhar)* | `Paper_ICSEMT2026` | Highlighted **Sustainable Techniques** and reduced power consumption in consumer hardware. | **IEEE Format**. |
| **WAMS 2026** *(Telangana)* | `Paper_WAMS2026` | Shifted focus towards **IoT-enabled vehicles** and wireless edge computing (fits their Track 1: AI/ML in IoT). | **IEEE Format** (Double column, up to 6 pages). Fits perfectly. |
| **WcAISR 2026** *(Mohali)* | `Paper_WcAISR2026` | Rephrased abstract to target **Autonomous Intelligent Systems** and robotic deployment. | **IEEE or Springer**. Currently set up natively as IEEE. |

---

## 2. Professional Diagram Design (Based on Batchmate's PPT)

I extracted and studied the layout your batchmate (Shubham Vaidya) used in their "SFF-DUCK" paper presentation. Their presentation is highly professional because it breaks down complex architectures into named modules, clear computational tables, and logical sequences. 

Here is how you can apply their approach to revamp your **MobileNetV3-CBAM-UNet** architecture diagram and slides:

### A. Give the Model a Catchy, Short Name (Like "SFF-DUCK")
Your current model is `MobileNetV3-CBAM-UNet`. It's incredibly descriptive but a bit of a mouthful for slides. 
*   **Suggestion:** Call it **CMA-UNet** (CBAM-Augmented MobileNetV3 UNet) or **L-FADe** (Lightweight Focal-Attention Decoder). Giving it an acronym makes it sound like a highly standardized, professional framework.

### B. Segment the Diagram Logically
Instead of one massive block of layers, visually separate your diagram into 3 distinct zones, similar to how Shubham divided their "5-level U-Net style encoder-decoder":
1.  **Zone 1: The Backbone (Encoder)**: Clearly label *MobileNetV3-Small (Frozen/Pre-trained)*. Group the layers into E1, E2, E3, E4. Show dimensionality.
2.  **Zone 2: The Attention Bridge (CBAM)**: Don't just draw an arrow. Draw a zoomed-in box for the **CBAM Module** showing the *Channel Attention Module (CAM)* and *Spatial Attention Module (SAM)* working sequentially. Your batchmate dedicated an entire slide (Slide 14) just explaining the "Selective Feature Fusion"—you should do this for CBAM!
3.  **Zone 3: The Decoder**: Label this "Asymmetric UNet Decoder". Show the transposed convolutions explicitly.

### C. Describe it as a "Workflow"
Instead of saying "Here is the model", describe it as a "Multi-step Pipeline" on your slide:
*   **Step 1:** Lightweight Feature Extraction via BNeck blocks.
*   **Step 2:** Spatial-Channel refinement mapping via CBAM.
*   **Step 3:** Imbalance-aware optimization via Combined Focal-Dice Loss.

### D. Computational Efficiency Table
Your batchmate included a dedicated slide (Slide 17) for a **Computational Efficiency Comparison**. You have this data as well, but highlighting it visually makes a huge impact!
Create a table in your diagram/PPT containing:
*   **Total Parameters**: 3.4M (Ours) vs 20M+ (SCNN/LaneNet)
*   **Inference Speed**: 84 FPS
*   **VRAM Usage**: < 1GB 

### E. Qualitative Case Studies
On Slide 18 of the batchmate's PPT, they didn't just show random outputs. They categorized them logically:
*   **Case 1: Large Polyp** 
*   **Case 2: Small Polyp**
*   **Case 3: Flat Polyp**
For your paper/PPT, format your outputs into explicitly named edge cases:
*   **Case 1: Severe Curvature (Sharp turns)**
*   **Case 2: Multi-vehicle Occlusion**
*   **Case 3: Faded lane markings**
*   **Case 4: Complex Lighting (Night/Shadows)**

> [!TIP]
> **Tool Recommendation for Redrawing:** To match the professional geometric look of your batchmate's slides, try using **draw.io (app.diagrams.net)** or **Microsoft Visio**. Use strict snapping, consistent line weights (e.g., 1.5pt), and soft pastel colors (Light blue for Encoder, Light purple for Decoder, Soft green for CBAM) to recreate the professional aesthetic.
