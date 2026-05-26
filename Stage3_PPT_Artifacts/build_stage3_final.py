"""
Stage 3 PPT Builder — Ashutosh Patel
Uses Stage-2 PPT as template for styling/slide dimensions.
Adds all new content, tables, and images for the updated research.
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor

# ── Paths ──────────────────────────────────────────────
TEMPLATE = r"c:\Users\ashut\Documents\Research_Work\Stage-2_PPT_ashutosh.pptx"
FIGURES  = r"c:\Users\ashut\Documents\Research_Work\Paper_LaTeX\figures"
ARTIFACTS = r"c:\Users\ashut\Documents\Research_Work\Stage3_PPT_Artifacts"
OUTPUT   = os.path.join(ARTIFACTS, "Stage-3_Ashutosh_Final_v5.pptx")

# ── Load template to get dimensions & master ───────────
template_prs = Presentation(TEMPLATE)
slide_w = template_prs.slide_width
slide_h = template_prs.slide_height

prs = Presentation()
prs.slide_width = slide_w
prs.slide_height = slide_h

# ── Color palette ──────────────────────────────────────
DARK_BLUE   = RGBColor(0x1A, 0x23, 0x7E)
MED_BLUE    = RGBColor(0x25, 0x5C, 0x99)
LIGHT_BLUE  = RGBColor(0xD6, 0xEA, 0xF8)
WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
BLACK       = RGBColor(0x00, 0x00, 0x00)
DARK_GRAY   = RGBColor(0x33, 0x33, 0x33)
ACCENT_GREEN = RGBColor(0x27, 0xAE, 0x60)
ACCENT_ORANGE = RGBColor(0xE6, 0x7E, 0x22)
TABLE_HEADER = RGBColor(0x1A, 0x23, 0x7E)
TABLE_ALT    = RGBColor(0xEB, 0xF5, 0xFB)

# ── Helper Functions ───────────────────────────────────
def add_colored_bg(slide, color=DARK_BLUE):
    """Add a colored rectangle as slide background."""
    bg = slide.shapes.add_shape(1, 0, 0, slide_w, slide_h)  # MSO_SHAPE.RECTANGLE
    bg.fill.solid()
    bg.fill.fore_color.rgb = color
    bg.line.fill.background()
    # Move to back
    sp = bg._element
    sp.getparent().remove(sp)
    slide.shapes._spTree.insert(2, sp)

def add_bottom_bar(slide, text="Department of Computer Science and Engineering | Dr. B R Ambedkar NIT Jalandhar", page_num=""):
    """Add footer bar at bottom of slide."""
    bar = slide.shapes.add_shape(1, 0, slide_h - Inches(0.45), slide_w, Inches(0.45))
    bar.fill.solid()
    bar.fill.fore_color.rgb = DARK_BLUE
    bar.line.fill.background()
    tf = bar.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(8)
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    
    if page_num:
        pg = slide.shapes.add_textbox(slide_w - Inches(0.7), slide_h - Inches(0.45), Inches(0.6), Inches(0.4))
        pg.text_frame.paragraphs[0].text = str(page_num)
        pg.text_frame.paragraphs[0].font.size = Pt(10)
        pg.text_frame.paragraphs[0].font.color.rgb = WHITE
        pg.text_frame.paragraphs[0].alignment = PP_ALIGN.RIGHT

def add_title_textbox(slide, text, left=Inches(0.5), top=Inches(0.3), width=None, height=Inches(0.7), font_size=Pt(28), color=DARK_BLUE, bold=True):
    if width is None:
        width = slide_w - Inches(1.0)
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = font_size
    p.font.color.rgb = color
    p.font.bold = bold
    p.alignment = PP_ALIGN.LEFT
    return txBox

def add_body_textbox(slide, bullets, left=Inches(0.6), top=Inches(1.2), width=None, height=None, font_size=Pt(14)):
    if width is None:
        width = slide_w - Inches(1.2)
    if height is None:
        height = slide_h - Inches(2.0)
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, bullet in enumerate(bullets):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        
        is_sub = bullet.startswith("  - ") or bullet.startswith("  •")
        is_heading = bullet.startswith("**") and bullet.endswith("**")
        
        if is_heading:
            p.text = bullet.strip("*")
            p.font.bold = True
            p.font.size = Pt(15)
            p.font.color.rgb = DARK_BLUE
        elif is_sub:
            p.text = bullet.strip()
            p.level = 1
            p.font.size = Pt(12)
            p.font.color.rgb = DARK_GRAY
        else:
            p.text = bullet
            p.font.size = font_size
            p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(4)
    return txBox

def add_table(slide, headers, rows, left=Inches(0.5), top=Inches(1.5), width=None, row_height=Inches(0.35), col_widths=None):
    if width is None and col_widths is None:
        width = slide_w - Inches(1.0)
    elif col_widths is not None:
        width = sum(col_widths)
        
    n_rows = len(rows) + 1
    n_cols = len(headers)
    
    table_shape = slide.shapes.add_table(n_rows, n_cols, left, top, width, row_height * n_rows)
    table = table_shape.table
    
    if col_widths is not None:
        for j, cw in enumerate(col_widths):
            table.columns[j].width = cw
    else:
        col_w = int(width / n_cols)
        for j in range(n_cols):
            table.columns[j].width = col_w
    
    # Header row
    for j, h in enumerate(headers):
        cell = table.cell(0, j)
        cell.text = str(h)
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(9) if col_widths else Pt(10)
            p.font.bold = True
            p.font.color.rgb = WHITE
            p.alignment = PP_ALIGN.CENTER
        cell.fill.solid()
        cell.fill.fore_color.rgb = TABLE_HEADER
    
    # Data rows
    for i, row_data in enumerate(rows):
        for j, val in enumerate(row_data):
            cell = table.cell(i + 1, j)
            cell.text = str(val)
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(8.5) if col_widths else Pt(9)
                p.font.color.rgb = BLACK
                p.alignment = PP_ALIGN.LEFT if col_widths else PP_ALIGN.CENTER
            if i % 2 == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = TABLE_ALT
    
    return table_shape

def add_image(slide, img_path, left=Inches(0.5), top=Inches(1.5), width=None, height=None):
    if os.path.exists(img_path):
        kwargs = {"left": left, "top": top}
        if width:
            kwargs["width"] = width
        if height:
            kwargs["height"] = height
        if not width and not height:
            kwargs["height"] = Inches(4.5)
        return slide.shapes.add_picture(img_path, **kwargs)
    return None

def new_slide():
    return prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout

# ════════════════════════════════════════════════════════
# SLIDE 1: Title Slide
# ════════════════════════════════════════════════════════
s = new_slide()
add_colored_bg(s, DARK_BLUE)

add_title_textbox(s, "Lightweight Semantic Lane Detection\nvia CBAM-Augmented MobileNetV3-UNet\nwith Combined Focal-Dice Loss",
    left=Inches(0.8), top=Inches(0.8), width=slide_w - Inches(1.6), height=Inches(2.5),
    font_size=Pt(30), color=WHITE)

add_body_textbox(s, [
    "Stage 3 Presentation",
    "",
    "Ashutosh Patel",
    "Supervisor: Dr. Rajeesh Rani",
    "",
    "Department of Computer Science and Engineering",
    "Dr. B R Ambedkar National Institute of Technology Jalandhar",
], left=Inches(0.8), top=Inches(3.5), width=slide_w - Inches(1.6), height=Inches(2.5), font_size=Pt(16))
# Recolor body text white
for shape in s.shapes:
    if hasattr(shape, "text_frame"):
        for p in shape.text_frame.paragraphs:
            try:
                if p.font.color.rgb != WHITE:
                    p.font.color.rgb = RGBColor(0xCC, 0xDD, 0xEE)
            except AttributeError:
                p.font.color.rgb = RGBColor(0xCC, 0xDD, 0xEE)

# ════════════════════════════════════════════════════════
# SLIDE 2: Outline
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="2")
add_title_textbox(s, "Outline")
add_table(s, ["Sr. No.", "Topic"], [
    ["1", "Introduction"],
    ["2", "Dataset"],
    ["3", "Literature Survey"],
    ["4", "Research Gaps"],
    ["5", "Problem Statement"],
    ["6", "Research Objectives"],
    ["7", "Proposed Methodology"],
    ["8", "Results & Analysis"],
    ["9", "Conclusion & Future Work"],
    ["10", "References"],
], top=Inches(1.3))

# ════════════════════════════════════════════════════════
# SLIDE 3: Introduction
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="3")
add_title_textbox(s, "Introduction")
add_body_textbox(s, [
    "**What is Lane Detection?**",
    "Lane detection identifies road lane markings from camera images, enabling vehicles to understand driving corridors.",
    "",
    "**Why It Matters:**",
    "• Foundation for autonomous driving and ADAS (Advanced Driver-Assistance Systems).",
    "• Enables lane-keeping assistance, lane departure warnings, and trajectory planning.",
    "• Safety-critical: incorrect detection can lead to accidents.",
    "",
    "**Key Challenges:**",
    "• Extreme class imbalance: Lane pixels occupy <5% of the image.",
    "• Environmental variability: Night, rain, fog, tunnels, shadows.",
    "• Thin structures: Lane markings are narrow and easily lost in processing.",
])

# ════════════════════════════════════════════════════════
# SLIDE 4: Applications
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="4")
add_title_textbox(s, "Lane Detection: Applications")
add_body_textbox(s, [
    "**Autonomous Vehicles**",
    "• Self-driving cars and taxis — core navigation module.",
    "• Automated lane keeping and lane change planning.",
    "",
    "**Advanced Driver-Assistance Systems (ADAS)**",
    "• Lane Departure Warning (LDW).",
    "• Lane Keeping Assist (LKA).",
    "• Adaptive Cruise Control integration.",
    "",
    "**Other Applications**",
    "• HD Map construction for autonomous fleets.",
    "• Traffic monitoring and road condition assessment.",
    "• Driver behavior monitoring systems.",
])

# ════════════════════════════════════════════════════════
# SLIDE 5: Dataset
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="5")
add_title_textbox(s, "Dataset: TuSimple Benchmark")
add_body_textbox(s, [
    "**TuSimple Lane Detection Dataset**",
    "• 3,626 training clips + 2,782 testing clips.",
    "• US highway driving footage, clear weather conditions.",
    "• Pixel-level segmentation labels for up to 5 lanes per frame.",
    "",
    "**Our Preprocessing:**",
    "• All images resized to 256 × 512 pixels.",
    "• Dynamic augmentation pipeline applied to training data only.",
    "",
    "**Augmentation Transforms (simulating real-world):**",
    "• Horizontal Flip (p=0.5) — left/right lane variation.",
    "• Random Rotation ±5° (p=0.5) — camera pitch simulation.",
    "• Color Jitter (p=0.5) — brightness, contrast, saturation changes.",
    "• Gaussian Blur (p=0.3) — rain / dirty lens simulation.",
    "• Gamma Correction (p=0.5) — day/night/tunnel transitions.",
])

# ════════════════════════════════════════════════════════
# SLIDE 6: Augmentation Pipeline (Image)
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="6")
add_title_textbox(s, "Data Augmentation Pipeline")
aug_img = os.path.join(ARTIFACTS, "augmentation_pipeline.png")
add_image(s, aug_img, left=Inches(0.8), top=Inches(1.3), width=slide_w - Inches(1.6))

# ════════════════════════════════════════════════════════
# SLIDE 7: Literature Survey Table 1
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="7")
add_title_textbox(s, "Literature Survey", font_size=Pt(24))
lit_headers = ["Author(s)", "Title", "Publication", "Technique Used", "Dataset", "Key Findings", "Challenges"]
lit_cols_w = [Inches(1.0), Inches(2.15), Inches(0.85), Inches(1.4), Inches(0.9), Inches(1.5), Inches(1.5)]
rows_7 = [
    ["Tang et al. (2025)", "SGPLane: Efficient lane detection via sampled grid points for autonomous driving", "Fundamental\nResearch", "Sampled grid points, CNN, regression branch", "TuSimple,\nReal-world", "96.84% accuracy on TuSimple, 76.85% on real-world test", "Complex post-processing, gap to downstream applications"],
    ["Al Mamun et al. (2023)", "A deep learning approach for lane marking detection applying encode-decode instant segmentation network", "Heliyon", "EDIS-Net, E-Net architecture, DBSCAN", "TuSimple,\nCalTech", "97.39% accuracy on TuSimple, 97.07% on CalTech", "Environmental factors (light variation, shadows, curves)"],
]
add_table(s, lit_headers, rows_7, left=Inches(0.15), top=Inches(1.2), row_height=Inches(0.6), col_widths=lit_cols_w)

# ════════════════════════════════════════════════════════
# SLIDE 8: Literature Survey Table 2
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="8")
add_title_textbox(s, "Literature Survey (Cont.)", font_size=Pt(24))
rows_8 = [
    ["Bashree et al. (2025)", "Efficient MobileNet Backbone and Cascade Fusion in CFRNet for Robust Lane Detection", "IEEE Access", "MobileNet backbone + Cascade Fusion", "TuSimple", "98.28% Acc., 259 FPS, 1.57M params", "Lacks pretrained ImageNet features"],
    ["Hou et al. (2019)", "Learning Lightweight Lane Detection CNNs by Self Attention Distillation", "ICCV", "Self-Attention Distillation (SAD)", "TuSimple,\nCULane", "95.92% Acc. (TuSimple),\nlightweight model", "No explicit handling of extreme class imbalance"],
    ["Pan et al. (2018)", "Spatial As Deep: Spatial CNN for Traffic Scene Understanding", "AAAI", "Spatial CNN (SCNN), message passing", "TuSimple,\nCULane", "96.53% Acc. (TuSimple)", "Computationally heavy (~20M param, 7 FPS)"],
]
add_table(s, lit_headers, rows_8, left=Inches(0.15), top=Inches(1.2), row_height=Inches(0.6), col_widths=lit_cols_w)

# ════════════════════════════════════════════════════════
# SLIDE 9: Research Gaps
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="9")
add_title_textbox(s, "Research Gaps")
add_body_textbox(s, [
    "**Gap 1: Computational Heavyweight Encoders**",
    "Existing SOTA models (SCNN, CLRNet) rely on ResNet-50/101 backbones with 20–30M+ parameters, making them unsuitable for edge/embedded deployment.",
    "",
    "**Gap 2: Inadequate Class Imbalance Handling**",
    "Most lightweight models use standard Cross-Entropy loss, causing the network to be biased toward the 95% background class and ignore thin lane pixels.",
    "",
    "**Gap 3: Loss of Thin Structures in Lightweight Models**",
    "Mobile-scale networks lose high-frequency spatial data (thin lane edges) during aggressive downsampling, without mechanisms to recover fine structural details.",
], font_size=Pt(13))

# ════════════════════════════════════════════════════════
# SLIDE 10: Problem Statement
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="10")
add_title_textbox(s, "Problem Statement")
add_body_textbox(s, [
    "How to design an end-to-end semantic lane segmentation model that balances extreme resource efficiency (<5M parameters, real-time FPS) with competitive pixel-level precision?",
    "",
    "Specifically:",
    "",
    "• How to leverage pretrained lightweight backbones (MobileNetV3) for lane segmentation while preserving thin lane boundary details through skip connections?",
    "",
    "• How to combat the severe class imbalance (95% background vs 5% lanes) inherent in lane segmentation tasks?",
    "",
    "• How to achieve real-time inference (>60 FPS) on consumer-grade hardware (RTX 3050 6GB) without sacrificing detection accuracy?",
], font_size=Pt(14))

# ════════════════════════════════════════════════════════
# SLIDE 11: Research Objectives
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="11")
add_title_textbox(s, "Research Objectives")
add_body_textbox(s, [
    "**Objective 1:** Integrate a frozen-pretrained MobileNetV3-Small encoder within an asymmetric UNet decoder to achieve lane segmentation with minimal parameters (~3.4M).",
    "",
    "**Objective 2:** Implement CBAM (Convolutional Block Attention Module) in the decoder path to force the network to prioritize thin, elongated lane structures.",
    "",
    "**Objective 3:** Design a Combined Focal-Dice Loss function that simultaneously penalizes hard misclassifications and optimizes geometric overlap.",
    "",
    "**Objective 4:** Systematically ablate each component to quantify individual contributions and validate design decisions.",
], font_size=Pt(13))

# ════════════════════════════════════════════════════════
# SLIDE 12: Architecture Overview (Image)
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="12")
add_title_textbox(s, "Proposed Architecture: MobileNetV3-CBAM-UNet", font_size=Pt(22))
arch_img = os.path.join(FIGURES, "architecture.png")
add_image(s, arch_img, left=Inches(0.5), top=Inches(1.2), width=slide_w - Inches(1.0))

# ════════════════════════════════════════════════════════
# SLIDE 13: Architecture Details (Generated Image)
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="13")
add_title_textbox(s, "Architecture: Encoder-Decoder Detail", font_size=Pt(22))
gen_arch = os.path.join(ARTIFACTS, "architecture_diagram.png")
add_image(s, gen_arch, left=Inches(0.5), top=Inches(1.2), width=slide_w - Inches(1.0))

# ════════════════════════════════════════════════════════
# SLIDE 14: Encoder Details
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="14")
add_title_textbox(s, "Encoder: MobileNetV3-Small (Pretrained)")
add_body_textbox(s, [
    "**Why MobileNetV3-Small?**",
    "• Designed by Google using hardware-aware Neural Architecture Search (NAS).",
    "• Uses inverted residual blocks + Squeeze-and-Excitation (SE) units.",
    "• Pretrained on ImageNet-1K — provides rich, transferable features.",
    "",
    "**Feature Extraction at 4 Scales:**",
], font_size=Pt(13))
add_table(s, ["Stage", "Backbone Layers", "Channels", "Stride", "Resolution"], [
    ["E1", "Backbone[0:1]", "16", "2", "128 × 256"],
    ["E2", "Backbone[1:4]", "24", "4", "64 × 128"],
    ["E3", "Backbone[4:9]", "48", "8", "32 × 64"],
    ["E4", "Backbone[9:13]", "576", "16", "16 × 32"],
], top=Inches(3.5))

# ════════════════════════════════════════════════════════
# SLIDE 15: CBAM Mechanism (Image)
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="15")
add_title_textbox(s, "CBAM: Convolutional Block Attention Module", font_size=Pt(22))
cbam_img = os.path.join(ARTIFACTS, "cbam_mechanism.png")
add_image(s, cbam_img, left=Inches(0.5), top=Inches(1.2), width=slide_w - Inches(1.0))

# ════════════════════════════════════════════════════════
# SLIDE 16: CBAM Explanation
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="16")
add_title_textbox(s, "CBAM: How It Works")
add_body_textbox(s, [
    "**Channel Attention — \"What to look for\"**",
    "• Applies Global Average Pooling + Global Max Pooling to the feature map.",
    "• Both are passed through a shared MLP with bottleneck ratio r=16.",
    "• Outputs are summed and passed through Sigmoid → Channel Attention Map Mc.",
    "• Mc is element-wise multiplied with input F to suppress irrelevant channels.",
    "",
    "**Spatial Attention — \"Where to look\"**",
    "• Takes the channel-refined features F'.",
    "• Applies channel-wise Average and Max pooling → concatenated → 7×7 Conv → Sigmoid.",
    "• Produces Spatial Attention Map Ms highlighting lane pixel locations.",
    "• Final output: F̂ = Ms ⊗ F' (refined features focusing on thin lanes).",
    "",
    "**Result:** Only +11,400 parameters added, but convergence is stabilized and lane focus is sharpened."
], font_size=Pt(12))

# ════════════════════════════════════════════════════════
# SLIDE 17: Loss Function (Image)
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="17")
add_title_textbox(s, "Combined Focal-Dice Loss", font_size=Pt(24))
loss_img = os.path.join(ARTIFACTS, "loss_function_diagram.png")
add_image(s, loss_img, left=Inches(0.5), top=Inches(1.2), width=slide_w - Inches(1.0))

# ════════════════════════════════════════════════════════
# SLIDE 18: Loss Details
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="18")
add_title_textbox(s, "Loss Function: Detailed Explanation")
add_body_textbox(s, [
    "**The Problem: 95% Background vs 5% Lanes**",
    "Standard Cross-Entropy loss causes the model to predict \"all background\" for a free 95% accuracy score.",
    "",
    "**Focal Loss (α=0.25, γ=2.0):**",
    "• Down-weights easy background pixels using modulating factor (1-pt)^γ.",
    "• Forces network to focus on hard-to-classify thin lane pixels.",
    "",
    "**Dice Loss (ε=10⁻⁶):**",
    "• Directly optimizes the overlap (IoU) between predicted and ground truth masks.",
    "• Ensures geometric shape accuracy, not just pixel-by-pixel classification.",
    "",
    "**Combined Loss:**",
    "L_total = L_focal + 0.5 × L_dice",
    "",
    "Result: Smooth monotonic convergence over 20 epochs (57.6% loss reduction).",
], font_size=Pt(12))

# ════════════════════════════════════════════════════════
# SLIDE 19: Training Setup
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="19")
add_title_textbox(s, "Training Configuration")
add_table(s, ["Parameter", "Value"], [
    ["Framework", "PyTorch"],
    ["GPU", "NVIDIA RTX 3050 6GB (Laptop)"],
    ["Optimizer", "AdamW (weight decay = 10⁻⁴)"],
    ["Learning Rate", "10⁻³ → 10⁻⁵ (Cosine Annealing)"],
    ["Batch Size", "8"],
    ["Epochs", "20"],
    ["Input Resolution", "256 × 512"],
    ["Encoder Init", "ImageNet pretrained MobileNetV3-Small"],
    ["Decoder Init", "Random initialization"],
    ["VRAM Usage", "982 MB / 6,440 MB (15.3%)"],
    ["Training Time", "~50 minutes total"],
], top=Inches(1.3))

# ════════════════════════════════════════════════════════
# SLIDE 20: Training Loss Curve
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="20")
add_title_textbox(s, "Training Dynamics: Loss Convergence")
loss_curve = os.path.join(FIGURES, "training_loss.png")
add_image(s, loss_curve, left=Inches(1.5), top=Inches(1.3), height=Inches(4.5))

# ════════════════════════════════════════════════════════
# SLIDE 21: Ablation Study
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="21")
add_title_textbox(s, "Results: Ablation Study (2,782 Test Images)", font_size=Pt(22))
add_table(s, ["Model Variant", "CBAM", "Loss", "Aug", "F1 (%)", "mIoU (%)"], [
    ["Baseline", "✗", "Focal", "✗", "77.27", "62.96"],
    ["+ Augmentation", "✗", "Focal", "✓", "79.69", "66.24"],
    ["+ Combined Loss (F+D)", "✗", "F+D", "✓", "80.33", "67.12"],
    ["Full Model (Ours)", "✓", "F+D", "✓", "80.30", "67.09"],
], top=Inches(1.3))
add_body_textbox(s, [
    "",
    "Key Insight: Augmentation provides the largest single gain (+3.28 mIoU).",
    "Combined Loss adds +0.88 mIoU. CBAM stabilizes convergence with negligible overhead (+11,400 params).",
], left=Inches(0.6), top=Inches(3.8), font_size=Pt(12))

# ════════════════════════════════════════════════════════
# SLIDE 22: Ablation Chart
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="22")
add_title_textbox(s, "Ablation: Visual Comparison")
abl_img = os.path.join(FIGURES, "ablation_chart.png")
add_image(s, abl_img, left=Inches(1.0), top=Inches(1.3), height=Inches(4.5))

# ════════════════════════════════════════════════════════
# SLIDE 23: Comparison with SOTA
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="23")
add_title_textbox(s, "Results: Comparison with State-of-the-Art", font_size=Pt(22))
add_table(s, ["Method", "Year", "Params", "FPS", "F1 (%)", "Acc (%)"], [
    ["SCNN †", "2018", "~20M", "~7", "–", "96.53"],
    ["LaneNet †", "2018", "~20M", "50", "–", "95.22"],
    ["ENet-SAD †", "2019", "~0.9M", "–", "–", "95.92"],
    ["ERFNet", "2018", "~2.1M", "83", "–", "91.50"],
    ["CLRNet", "2022", "~30M", "~40", "–", "97.89"],
    ["LaneATT", "2021", "~12M", "250+", "–", "95.57"],
    ["CFRNet", "2025", "1.57M", "259", "–", "98.28"],
    ["Ours (Full Model)", "2026", "3.4M", "84", "80.30", "98.32"],
], top=Inches(1.3), row_height=Inches(0.38))
add_body_textbox(s, [
    "† Methods reporting TuSimple per-point accuracy (different evaluation protocol).",
    "Our model: Highest pixel accuracy (98.32%) with only 3.4M parameters — 83% reduction vs SCNN.",
], left=Inches(0.6), top=Inches(5.0), font_size=Pt(10))

# ════════════════════════════════════════════════════════
# SLIDE 24: Efficiency
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="24")
add_title_textbox(s, "Hardware Efficiency Profile")
add_table(s, ["Property", "Value"], [
    ["Total Parameters", "3,416,873"],
    ["GPU VRAM Usage (batch=8)", "982 MB / 6,440 MB (15.3%)"],
    ["Inference Speed", "84 FPS (batch=4, 256×512)"],
    ["Training Time (20 epochs)", "~50 minutes"],
    ["Input Resolution", "256 × 512"],
], top=Inches(1.3))
add_body_textbox(s, [
    "Only 15.3% VRAM utilization — substantial headroom for:",
    "• Higher-resolution inputs (480×854).",
    "• Larger batch sizes for faster training.",
    "• Deployment on even smaller GPUs or edge devices.",
], left=Inches(0.6), top=Inches(3.8), font_size=Pt(13))

# ════════════════════════════════════════════════════════
# SLIDE 25: Qualitative Results
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="25")
add_title_textbox(s, "Qualitative Results on TuSimple", font_size=Pt(22))
qual_img = os.path.join(FIGURES, "qualitative_results.png")
add_image(s, qual_img, left=Inches(0.3), top=Inches(1.2), width=slide_w - Inches(0.6))

# ════════════════════════════════════════════════════════
# SLIDE 26: Attention Maps
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="26")
add_title_textbox(s, "CBAM Attention Map Visualization", font_size=Pt(22))
attn_img = os.path.join(FIGURES, "attention_maps.png")
add_image(s, attn_img, left=Inches(0.3), top=Inches(1.2), width=slide_w - Inches(0.6))

# ════════════════════════════════════════════════════════
# SLIDE 27: Failure Cases
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="27")
add_title_textbox(s, "Failure Case Analysis", font_size=Pt(24))
fail_img = os.path.join(FIGURES, "failure_cases.png")
add_image(s, fail_img, left=Inches(5.0), top=Inches(1.2), height=Inches(4.0))
add_body_textbox(s, [
    "**Observed Failure Modes:**",
    "",
    "1. Lane merging/branching",
    "   (topology changes).",
    "",
    "2. Vehicle occlusion covering",
    "   lane markings ahead.",
    "",
    "3. Extremely low-contrast",
    "   markings under heavy shadow.",
    "",
    "These motivate evaluation on",
    "CULane's challenging scenarios.",
], left=Inches(0.5), top=Inches(1.3), width=Inches(4.2), font_size=Pt(13))

# ════════════════════════════════════════════════════════
# SLIDE 28: Conclusions
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="28")
add_title_textbox(s, "Conclusions")
add_body_textbox(s, [
    "**Key Contributions:**",
    "• Proposed MobileNetV3-CBAM-UNet — a lightweight yet high-accuracy lane detection model.",
    "• Achieved 98.32% pixel accuracy with only 3.4M parameters at 84 FPS.",
    "• Combined Focal-Dice Loss robustly handles the 95:5 background-to-lane imbalance.",
    "• Ablation study confirms augmentation as the dominant performance contributor.",
    "",
    "**Future Work:**",
    "• Extend evaluation to CULane dataset (night, shadow, crowded scenarios).",
    "• Explore MobileNetV3-Large for scalability analysis.",
    "• Add multi-class lane instance segmentation (distinguish individual lanes).",
    "• Evaluate at higher resolutions (480 × 854) with available VRAM headroom.",
], font_size=Pt(13))

# ════════════════════════════════════════════════════════
# SLIDE 29: References
# ════════════════════════════════════════════════════════
s = new_slide()
add_bottom_bar(s, page_num="29")
add_title_textbox(s, "References")
add_body_textbox(s, [
    "[1] Pan, X. et al. (2018). Spatial As Deep: Spatial CNN for Traffic Scene Understanding. AAAI. [arxiv.org/abs/1712.06080]",
    "[2] Neven, D. et al. (2018). Towards End-to-End Lane Detection: Instance Segmentation Approach. [arxiv.org/abs/1802.05591]",
    "[3] Hou, Y. et al. (2019). Learning Lightweight Lane Detection CNNs by Self Attention Distillation. [arxiv.org/abs/1908.00821]",
    "[4] Woo, S. et al. (2018). CBAM: Convolutional Block Attention Module. ECCV. [arxiv.org/abs/1807.06521]",
    "[5] Howard, A. et al. (2019). Searching for MobileNetV3. ICCV. [arxiv.org/abs/1905.02244]",
    "[6] Ronneberger, O. et al. (2015). U-Net: Convolutional Networks for Biomedical Image Segmentation. [arxiv.org/abs/1505.04597]",
    "[7] Lin, T.-Y. et al. (2017). Focal Loss for Dense Object Detection. ICCV. [arxiv.org/abs/1708.02002]",
    "[8] Zheng, T. et al. (2022). CLRNet: Cross Layer Refinement Network for Lane Detection. CVPR. [arxiv.org/abs/2203.10350]",
    "[9] Tabelini, L. et al. (2021). Keep Your Eyes on the Lane: Real-time Attention-based Lane Detection. [arxiv.org/abs/2010.12035]",
    "[10] Bashree, N. et al. (2025). Efficient MobileNet Backbone and Cascade Fusion in CFRNet. IEEE Access. [github.com/XYQ1517/CFRNet]",
    "[11] Luo, Y. et al. (2023). Lane Line Detection Based on Improved UNet Network. ICIIBMS."
], font_size=Pt(10))

# ════════════════════════════════════════════════════════
# SLIDE 30: Thank You
# ════════════════════════════════════════════════════════
s = new_slide()
add_colored_bg(s, DARK_BLUE)
add_title_textbox(s, "Thank You!",
    left=Inches(0.5), top=Inches(2.0), width=slide_w - Inches(1.0),
    font_size=Pt(44), color=WHITE)
add_body_textbox(s, [
    "Ashutosh Patel",
    "ashutoshpatel028@gmail.com",
    "",
    "Supervisor: Dr. Rajeesh Rani",
    "Department of Computer Science and Engineering",
    "Dr. B R Ambedkar NIT Jalandhar",
], left=Inches(0.5), top=Inches(3.5), width=slide_w - Inches(1.0), font_size=Pt(16))
for shape in s.shapes:
    if hasattr(shape, "text_frame"):
        for p in shape.text_frame.paragraphs:
            try:
                if p.font.color.rgb != WHITE:
                    p.font.color.rgb = RGBColor(0xCC, 0xDD, 0xEE)
            except AttributeError:
                p.font.color.rgb = RGBColor(0xCC, 0xDD, 0xEE)
            p.alignment = PP_ALIGN.CENTER

# ── Save ───────────────────────────────────────────────
prs.save(OUTPUT)
print(f"Stage 3 PPT saved to: {OUTPUT}")
print(f"Total slides: {len(prs.slides)}")
