import collections 
import collections.abc
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

def add_slide(prs, title, content_bullets):
    slide_layout = prs.slide_layouts[1] # Title and Content
    slide = prs.slides.add_slide(slide_layout)
    title_shape = slide.shapes.title
    title_shape.text = title
    body_shape = slide.placeholders[1]
    tf = body_shape.text_frame
    tf.text = content_bullets[0]
    for bullet in content_bullets[1:]:
        p = tf.add_paragraph()
        p.text = bullet
        p.level = 0
    return slide

prs = Presentation()

# Slide 1: Title
title_slide_layout = prs.slide_layouts[0]
slide = prs.slides.add_slide(title_slide_layout)
title = slide.shapes.title
subtitle = slide.placeholders[1]
title.text = "Lightweight Semantic Lane Detection via CBAM-Augmented MobileNetV3-UNet\nwith Combined Focal-Dice Loss"
subtitle.text = "Stage 3 Presentation\n\nAshutosh Patel\nSupervisor: Dr. Rajeesh Rani\nDepartment of Computer Science and Engineering\nDr. B R Ambedkar National Institute of Technology Jalandhar"

# Slide 2: Overview
add_slide(prs, "Overview", [
    "Introduction",
    "Dataset",
    "Literature Review",
    "Research Gaps",
    "Problem Statement",
    "Research Objectives",
    "Methodology",
    "Work Done",
    "Results",
    "References"
])

# Slide 3: Introduction
add_slide(prs, "Introduction", [
    "Accurate lane detection is critical for Autonomous Driving and Advanced Driver-Assistance Systems (ADAS).",
    "Challenges in Lane Detection:",
    "- Extreme Class Imbalance: Lanes occupy <5% of image pixels.",
    "- Environmental Factors: Illumination changes, shadows, and weather conditions.",
    "- Structural Thinness: Lane boundaries are narrow and easily lost in processing.",
    "Requirement: High-accuracy detection with low computational overhead for edge deployment."
])

# Slide 4: Dataset
add_slide(prs, "Dataset: TuSimple", [
    "Selected Benchmark: TuSimple Lane Detection Dataset.",
    "Characteristics:",
    "- Environment: Clear weather, US highway driving footage.",
    "- Clips: 3,626 training clips, 2,782 testing clips.",
    "- Annotations: Pixel-level segmentation masks for up to 5 lanes.",
    "Data Preprocessing:",
    "- Resized images to 256x512 resolution for optimal GPU utilization.",
    "- Complex augmentation pipeline (gamma, blur, jitter, flip, rotate) to simulate adverse weather."
])

# Slide 5: Literature Review
add_slide(prs, "Literature Review", [
    "1. Segmentation Methods:",
    "- SCNN (Pan et al., 2018): Spatial convolution for message passing (96.53% Acc). High parameters (~20M).",
    "- LaneNet (Neven et al., 2018): Instance segmentation approach. Slow inference on standard edge hardware.",
    "2. Lightweight Approaches:",
    "- ENet-SAD (Hou et al., 2019): ~0.9M parameters, but primarily tuned for structural continuity.",
    "- CFRNet (Bashree et al., 2025): Uses MobileNet backbone with 1.57M params achieving 259 FPS.",
    "3. Attention mechanisms:",
    "- CBAM (Woo et al., 2018): Channel & Spatial attention reduces noise.",
    "- Improved UNet with CBAM (Luo et al., 2023): Achieves high accuracy but uses heavy standard encoders."
])

# Slide 6: Research Gaps
add_slide(prs, "Research Gaps", [
    "Computational Heavyweight Encoders:",
    "- Existing state-of-the-art models (like standard UNet or SCNN) rely on extremely deep encoders (ResNet-50) resulting in 20M-30M parameters.",
    "Class Imbalance Handling:",
    "- Most lightweight models use simple Cross-Entropy, causing background dominance (model ignores thin lanes).",
    "Insufficient Feature Extraction for Thin Structures:",
    "- Mobile networks lose high-frequency shape data (thin lanes) when continuously down-sampled without spatial reinvigoration."
])

# Slide 7: Problem Statement
add_slide(prs, "Problem Statement", [
    "How to design an end-to-end semantic lane segmentation model that balances extreme resource efficiency (under 5M parameters, high FPS) with competitive pixel-level precision on standard highways?",
    "Specifically, how to combat the severe class imbalance of lane pixels while remaining lightweight enough to run ~84+ FPS on a consumer laptop?"
])

# Slide 8: Research Objectives
add_slide(prs, "Research Objectives", [
    "Objective 1: Integrate a frozen-pretrained MobileNetV3-Small encoder within an asymmetric UNet to slash parameter counts.",
    "Objective 2: Implement a Convolutional Block Attention Module (CBAM) in the decoder to force the network to prioritize thin topological structures.",
    "Objective 3: Design a Combined Focal-Dice Loss function to simultaneously punish hard misclassifications and optimize geometrical overlap.",
    "Objective 4: Analyze performance against SCNN and LaneNet on the TuSimple benchmark under constrained computation (RTX 3050 6GB)."
])

# Slide 9: Methodology
add_slide(prs, "Methodology Overview", [
    "1. Encoder-Decoder formulation:",
    "- Encoder: MobileNetV3-Small (Pretrained on ImageNet). Four multi-scale feature extractions (Stride 2 to 16).",
    "- Decoder: Asymmetric UNet restoring spatial dimensions.",
    "2. CBAM Integration:",
    "- Channel Attention: Discards background context feature maps.",
    "- Spatial Attention: Locates exact coordinates of lane pixels.",
    "3. Imbalance Handling:",
    "- Focal Loss + Dice Loss combined."
])

# Slide 10: Work Done
add_slide(prs, "Work Done (Pipeline Construction)", [
    "Data Augmentation Engine Engine:",
    "- Built randomized pipeline: Color Jitter (simulation of tunnel lighting), Gaussian Blur (rain), Rotations (pitch variation).",
    "Architecture Implementation:",
    "- Hooked PyTorch MobileNetV3 features to UNet upsampling blocks via skip connections.",
    "- Applied CBAM specifically after double-convolution decoder blocks to refine semantic upsampling.",
    "Loss formulation:",
    "- Calculated combined weighted gradient: L_total = L_focal + (0.5 * L_dice)."
])

# Slide 11: Results (Ablation)
add_slide(prs, "Results: Ablation Study", [
    "Evaluated components independently over 2,782 TuSimple test images.",
    "1. Baseline (Focal Loss only): 77.27% F1 | 62.96% mIoU",
    "2. + Augmentation: 79.69% F1 | 66.24% mIoU (+3.28% jump)",
    "3. + Combined Loss (Focal+Dice): 80.33% F1 | 67.12% mIoU",
    "4. Full Model (Ours) w/ CBAM: 80.30% F1 | 67.09% mIoU",
    "Key Takeaway: The robust augmentation pipeline simulating scene transitions accounted for the most massive singular jump, while CBAM stabilized convergence."
])

# Slide 12: Results (State-of-the-Art)
add_slide(prs, "Results: Comparison with SOTA", [
    "Versus Heavy Models:",
    "- SCNN (~20M Params, 7 FPS).",
    "- LaneNet (~20M Params, 50 FPS).",
    "Ours (MobileNetV3-CBAM-UNet):",
    "- Parameters: 3.4M (83% reduction vs SCNN).",
    "- Speed: 84 FPS on RTX 3050.",
    "- Pixel Accuracy: 98.32%.",
    "The model utilizes only 982 MB out of 6.4 GB VRAM (15.3%), making it extremely viable for edge device quantization."
])

# Slide 13: Conclusions
add_slide(prs, "Conclusions", [
    "Proposed a highly efficient lane semantic segmentation network using MobileNetV3 and UNet.",
    "Successfully addressed severe background class imbalances utilizing a dual focal-dice loss strategy.",
    "Hardware footprint proves deployment capability to embedded ICs (only 3.4M params).",
    "Future Work:",
    "- Extending tests to CULane dataset for extreme night/shadow handling.",
    "- Converting binary segmentation to Multi-Class Instance Segmentation."
])

prs.save(r'c:\Users\ashut\Documents\Research_Work\Stage3_PPT_Artifacts\Stage-3_Ashutosh_Generated.pptx')
print("PPT Generated Successfully!")
