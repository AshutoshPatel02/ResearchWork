import os
from pptx import Presentation
from pptx.util import Inches, Pt

def add_slide(prs, title, content_bullets, image_path=None):
    # Using 'Title and Content' layout
    slide_layout = prs.slide_layouts[1] 
    slide = prs.slides.add_slide(slide_layout)
    
    title_shape = slide.shapes.title
    title_shape.text = title
    body_shape = slide.placeholders[1]
    
    # If there is an image, make text smaller and push it to the left, or just put image at the bottom/right.
    if image_path and os.path.exists(image_path):
        body_shape.width = Inches(4.5)
        
        # Add picture on the right side
        left = Inches(5.0)
        top = Inches(2.0)
        # We limit height to 4.5 inches so it fits
        slide.shapes.add_picture(image_path, left, top, height=Inches(4.0))
        
    tf = body_shape.text_frame
    if content_bullets:
        tf.text = content_bullets[0]
        for bullet in content_bullets[1:]:
            p = tf.add_paragraph()
            p.text = bullet
            p.level = 0
            
    return slide

def add_full_image_slide(prs, title, image_path):
    slide_layout = prs.slide_layouts[5] # Title only
    slide = prs.slides.add_slide(slide_layout)
    title_shape = slide.shapes.title
    title_shape.text = title
    
    if os.path.exists(image_path):
        left = Inches(1.0)
        top = Inches(1.5)
        width = Inches(8.0)
        try:
            slide.shapes.add_picture(image_path, left, top, width=width)
        except:
            # If width calculation fails, just add it with max height
            slide.shapes.add_picture(image_path, left, top, height=Inches(5.5))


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
    "Results",
    "Conclusion",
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
    "- Complex augmentation pipeline (gamma, blur, jitter, flip, rotate) to simulate adverse weather conditions."
])

# Slide 5: Methodology
figures_path = r"c:\Users\ashut\Documents\Research_Work\Paper_LaTeX\figures"
arch_img = os.path.join(figures_path, "architecture.png")
add_full_image_slide(prs, "Methodology & Architecture", arch_img)

# Slide 6: Attention Maps
attn_img = os.path.join(figures_path, "attention_maps.png")
add_slide(prs, "CBAM Attention Mechanism", [
    "Convolutional Block Attention Module (CBAM) placed in the decoder.",
    "Channel Attention: Filters out irrelevant features (sky, off-road).",
    "Spatial Attention: Pinpoints exact lane markings.",
    "The attention maps dynamically shift focus to thin topologies, ignoring background clutter."
], attn_img)

# Slide 7: Loss Function
loss_img = os.path.join(figures_path, "training_loss.png")
add_slide(prs, "Combined Focal-Dice Loss", [
    "To handle 95% background imbalance:",
    "- Focal Loss: Down-weights easy background pixels, penalizes hard lane pixels.",
    "- Dice Loss: Directly optimizes Intersection over Union (IoU) ensuring geometric overlap.",
    "Results in smooth monotonic convergence over 20 epochs."
], loss_img)

# Slide 8: Ablation Study
ablation_img = os.path.join(figures_path, "ablation_chart.png")
loss_comp_img = os.path.join(figures_path, "loss_comparison.png")
img_to_use = ablation_img if os.path.exists(ablation_img) else loss_comp_img
add_full_image_slide(prs, "Ablation Study Results", img_to_use)

# Slide 9: Results vs SOTA
add_slide(prs, "Comparison with State-of-the-Art", [
    "SCNN (~20M Params): 96.53% Acc | ~7 FPS",
    "LaneNet (~20M Params): 95.22% Acc | 50 FPS",
    "CFRNet (1.57M Params): ~80% F1 | 259 FPS",
    "Ours (MobileNetV3-CBAM-UNet):",
    "- Parameters: 3.4M (83% reduction vs heavy encoders).",
    "- Performance: 98.32% Pixel Accuracy, 80.30% F1 Score.",
    "- Speed: 84 FPS on RTX 3050 Laptop GPU.",
    "High performance with only 15.3% VRAM consumption."
])

# Slide 10: Qualitative Results
qual_img = os.path.join(figures_path, "qualitative_results.png")
add_full_image_slide(prs, "Qualitative Results on TuSimple", qual_img)

# Slide 11: Failure Analysis
fail_img = os.path.join(figures_path, "failure_cases.png")
add_slide(prs, "Failure Case Analysis", [
    "Observed failure modes:",
    "- Lane merging and branching (topology changes).",
    "- Vehicle occlusion directly covering lane markings.",
    "- Extremely low-contrast markings under heavy shadow.",
    "These failures highlight the need for temporal tracking (video sequence context) rather than purely single-frame inference."
], fail_img)

# Slide 12: Conclusions
add_slide(prs, "Conclusions", [
    "Proposed an efficient MobileNetV3-UNet network for semantic lane detection.",
    "Hardware footprint is minuscule (3.4M parameters), highly suitable for embedded ADAS.",
    "CBAM and data augmentation critically enhance structural focus.",
    "Combined Focal-Dice Loss robustly stabilizes training against massive class imbalance."
])

ppt_path = r'c:\Users\ashut\Documents\Research_Work\Stage3_PPT_Artifacts\Stage-3_Ashutosh_v2_with_Images.pptx'
prs.save(ppt_path)
print(f"PPT with images saved to {ppt_path}")
