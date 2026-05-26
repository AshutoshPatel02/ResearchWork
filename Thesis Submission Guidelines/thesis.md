# Lightweight Semantic Lane Detection via CBAM-Augmented MobileNetV3-UNet with Combined Focal-Dice Loss

---

**M.Tech Thesis**

*Submitted in fulfillment of the requirements for the award of the degree of*

**Master of Technology in Computer Science and Engineering**

---

**Submitted by:**
**Ashutosh Arvind Patel**
(Roll No. 24203007)

**Under the Supervision of:**
**Dr. Rajneesh Rani**
Associate Professor

![NIT Jalandhar Logo](figures/logo.png)

**Department of Computer Science and Engineering**
**Dr. B R Ambedkar National Institute of Technology**
**Jalandhar, Punjab, India – 144008**
**(June, 2026)**

---

## Certificate

This is to certify that the dissertation titled **"Lightweight Semantic Lane Detection via CBAM-Augmented MobileNetV3-UNet with Combined Focal-Dice Loss"** submitted by **Ashutosh Arvind Patel** (Roll No. 24203007) to the Department of Computer Science and Engineering, Dr. B. R. Ambedkar National Institute of Technology, Jalandhar, is an authentic record of research work carried out during August 2025 to June 2026 under my supervision in partial fulfillment of the requirements for the award of the degree of **Master of Technology in Computer Science and Engineering**.

The matter presented in this dissertation has not been submitted by the candidate to any other university or institute for the award of any degree.

| | |
|---|---|
| **Ashutosh Arvind Patel** | **Dr. Rajneesh Rani** |
| Roll No. 24203007 | Associate Professor |
| M.Tech. (CSE), 4th Semester | Department of CSE |
| Department of CSE, NIT Jalandhar | Dr. B. R. Ambedkar NIT Jalandhar |

**Countersigned**

**Dr. Amrit Lal Sangal**
Professor and Head of Department
Department of Computer Science and Engineering
Dr. B R Ambedkar National Institute of Technology, Jalandhar

---

## Candidate's Declaration

I hereby certify that the work which is being presented in the report titled as **"Lightweight Semantic Lane Detection via CBAM-Augmented MobileNetV3-UNet with Combined Focal-Dice Loss"**, submitted in the partial fulfilment of the requirement for the award of Master of Technology degree in Computer Science and Engineering Department of the Dr B R Ambedkar National Institute of Technology, Jalandhar, India is a record of my research work carried out at Dr B R Ambedkar National Institute of Technology, Jalandhar, India, during the period of August 2025 to June 2026, under the supervision of Dr Rajneesh Rani.

The matter presented in this report has not been submitted in part or full to any other University or Institute for the award of any other degree.

**Ashutosh Arvind Patel**
Roll No – 24203007

This is to certify that the above statement made by the candidate is correct to the best of my knowledge.

**Dr Rajneesh Rani**
Associate Professor
[Supervisor]

---

## Acknowledgement

It is my privilege to express my deep appreciation and sincere gratitude to Dr Rajneesh Rani, Associate Professor, Department of Computer Science and Engineering of Dr B R Ambedkar National Institute of Technology, Jalandhar for giving me the opportunity to carry out this research under her invaluable guidance. Her dynamism, vision, sincerity and motivation have deeply inspired me throughout this work. The continuous encouragement and productive comments made the journey far easier than it would have been otherwise. Working under her profound knowledge and foresightedness was a lifetime experience, which helped me grow both as a researcher and as an individual.

My heartfelt thanks and supreme gratitude to my dearest parents, who always supported and encouraged me and to whom I owe my life for their constant support and blessings. I am also thankful to all my friends for their help and assistance in the successful completion of this work.

**Ashutosh Arvind Patel**
Roll No – 24203007

---

## Abstract

Lane markings on a road seem like a simple enough visual cue, but getting a machine to detect them reliably — across different lighting, weather, and road conditions — is trickier than it sounds. Most of the high-performing models in this space, things like SCNN and LaneNet, carry 20 to 50 million parameters. They work well on benchmarks, sure, but try running them on the kind of embedded hardware you'd find in a real car and you quickly run into trouble. The computational cost just doesn't fit.

This thesis describes **MobileNetV3-CBAM-UNet**, a lane segmentation architecture we built from the ground up to be both small and accurate. We paired a pretrained MobileNetV3-Small encoder with a lightweight asymmetric UNet decoder and placed Convolutional Block Attention Modules (CBAM) after each decoder stage. The encoder gives us strong low-level features without a massive parameter footprint, and CBAM lets the decoder zero in on the thin, elongated structures that lanes actually are.

Three things shaped the design in a big way. Lane pixels occupy less than 5% of any given frame, so training with vanilla cross-entropy leads the model to predict background everywhere — useless. We addressed this with a **Combined Focal-Dice loss** that punishes confident wrong predictions while pushing for better overlap with the ground truth. The TuSimple training set, at only about 3,600 images, is also pretty limited in terms of diversity. Our **five-stage augmentation pipeline** — horizontal flips, small rotations, color jitter, Gaussian blur, and gamma correction — was designed to simulate conditions the dataset doesn't cover. And because lane detection is safety-critical, we wanted a way to actually inspect what the model is paying attention to. The CBAM spatial attention maps turned out to be exactly that.

On the TuSimple test set (2,782 images), the model achieves **98.32% pixel accuracy**, **80.30% F1-score**, and **67.09% mean IoU** with just **3.4 million parameters**. It runs at **84 FPS** on our RTX 3050 6 GB laptop GPU, consuming only about 982 MB of VRAM — roughly 15% of what's available. Our ablation study with four model variants shows that augmentation provided the single largest boost (+3.28 mIoU), the combined loss added another +0.88 mIoU at zero extra compute cost, and CBAM contributed interpretability more than raw metric gains on this particular dataset.

Compared to the VGG-UNet baseline from Stage 2 (29.4M parameters, 98.20% pixel accuracy), MobileNetV3-CBAM-UNet represents an **8.6× reduction in model size** while matching or slightly exceeding pixel accuracy. We also prepared the CULane training and evaluation pipeline for future cross-dataset generalization experiments.

**Keywords:** Lane detection, MobileNetV3, UNet, CBAM, semantic segmentation, Focal Loss, Dice Loss, autonomous driving, ADAS, lightweight deep learning.

---

## List of Abbreviations

| Abbreviation | Full Form |
|:---|:---|
| ADAS | Advanced Driver Assistance Systems |
| CBAM | Convolutional Block Attention Module |
| CNN | Convolutional Neural Network |
| CSE | Computer Science and Engineering |
| FPS | Frames Per Second |
| GPU | Graphics Processing Unit |
| IoU | Intersection over Union |
| LR-ASPP | Lite Reduced Atrous Spatial Pyramid Pooling |
| MLP | Multi-Layer Perceptron |
| mIoU | Mean Intersection over Union |
| NAS | Neural Architecture Search |
| NIT | National Institute of Technology |
| ONNX | Open Neural Network Exchange |
| ReLU | Rectified Linear Unit |
| SCNN | Spatial Convolutional Neural Network |
| SE | Squeeze-and-Excitation |
| SOTA | State of the Art |
| VRAM | Video Random Access Memory |

---

# Chapter 1: Introduction

Anybody who has driven on Indian highways around dusk — or during light rain, or stuck behind a slow truck — understands how hard it can be to pick out lane markings. Humans manage. We squint, we compensate, we guess where the lines ought to be. A camera bolted to the windshield of a car doesn't have that luxury. Lane detection is the very first step in any Advanced Driver Assistance System (ADAS) or autonomous driving stack: if the vehicle doesn't know where the lane boundaries are, it can't plan a safe path. Full stop.

What exactly does "lane detection" mean? In practice, it means identifying the painted lines — solid, dashed, sometimes nearly invisible — that separate traffic lanes. The model produces a pixel-level mask of where those markings sit in the image. Getting this right matters even outside the context of fully self-driving cars. Basic lane-keeping assist and lane-departure warning systems depend on it entirely.

The challenge, as we discovered over the course of this project, isn't detecting lanes when conditions are good. On a sunny day with fresh paint on the road, almost anything works. The hard part is dealing with shadows from overpasses, headlight glare at night, worn-out paint on older roads, construction zones that mess up the usual markings, and so on. Classical approaches — run a Canny edge detector, fit lines with a Hough transform — handle the easy cases and then fall apart. Deep learning methods have pushed accuracy numbers much higher, but they tend to be heavy. Models in the 20 to 50 million parameter range. That's a lot of computation for a system that needs to run in real time on cheap embedded hardware.

## 1.1 Motivation

When we first started looking at existing models for this thesis, we hit a very practical wall. SCNN and LaneNet, the two methods most commonly cited in the lane detection literature, each carry around 20 million parameters. We could run them on our lab machine — an NVIDIA RTX 3050 laptop GPU with 6 GB of VRAM — but they ate up most of the available memory and left barely any headroom for batch processing or experimentation. Trying to iterate quickly was painful.

Smaller models exist. ENet, for example, is fast. But it was built for general semantic segmentation and trains from scratch. On a dataset as small as TuSimple's 3,626 training images, we found that models without pretrained ImageNet features converge slowly and plateau at lower accuracy. There's a sweet spot somewhere between "big model with pretrained weights" and "tiny model that trains from scratch," and nobody seemed to have found it for lane detection.

That gap motivated everything in this thesis. We wanted a model that could run comfortably on the GPU sitting on our desk — not some server-class A100 — while still producing numbers good enough to be competitive. The result is **MobileNetV3-CBAM-UNet**.

## 1.2 Scope and Objectives

The objectives for this work can be summarized as follows:

1. Achieve high pixel-level accuracy and lane-class F1-score on the TuSimple benchmark.
2. Run at real-time speeds (above 30 FPS) on consumer-grade GPU hardware.
3. Keep the total parameter count under 5 million — well below SCNN's ~20M and LaneNet's ~20M.
4. Break down how much each design component (augmentation, loss function, attention) actually contributes through a systematic ablation study.
5. Produce interpretable predictions through CBAM spatial attention maps so we can verify the model is actually looking at lane markings.
6. Lay the groundwork for cross-dataset evaluation on CULane.

## 1.3 Thesis Structure

The rest of this document is organized as follows. Chapter 2 covers the literature we reviewed and the methods that most influenced our design. Chapter 3 identifies the specific gaps we found in existing work. Chapter 4 states the problem formally, and Chapter 5 lists the concrete objectives. Chapter 6 presents our proposed methodology — the architecture, loss function, augmentation pipeline, and training setup. Chapter 7 walks through the experimental results in detail, including the ablation, comparisons with other methods, attention map analysis, and failure cases. Chapter 8 wraps things up with conclusions and directions for future work.

---

# Chapter 2: Literature Review

Lane detection has gone through a few distinct phases over the past decade or so. What follows is not meant as an exhaustive survey of every paper ever published on the topic. Instead, we focus on the methods, architectures, and design choices that directly shaped the decisions we made in our own work.

## 2.1 Classical and Early Deep Learning Methods

Before deep learning came along, lane detection was essentially an exercise in edge detection followed by geometric fitting. The standard recipe was: apply a Canny or Sobel filter to find edges, run a Hough transform to fit straight lines, and hope the lane markings show up. We actually coded this up early in the project as a baseline sanity check. It works — on the easier TuSimple images, at least. The moment you throw in shadows falling across the road, faded paint, or any kind of curve, the whole thing starts to break.

The big change came with deep CNNs. Pan et al. proposed SCNN (Pan et al., 2018), which propagates spatial messages along the rows and columns of the feature map. The idea is clever — lanes are thin and elongated, so passing information along these axes lets the network exploit that shape prior. SCNN hit 96.53% on TuSimple's per-point accuracy metric. LaneNet (Neven et al., 2018) took a different approach, treating each lane as a separate instance. They used a two-branch architecture — one branch for binary segmentation, the other for per-pixel embeddings that group pixels into lane instances. It reported 95.22% accuracy at about 50 FPS.

Both methods do well. But both rely on heavy encoders with tens of millions of parameters, which is a problem if you care about deployment.

## 2.2 Lightweight and Real-Time Approaches

The conversation in the field eventually shifted from "can we detect lanes?" to "can we detect lanes on a car's onboard processor?" Lighter models started appearing. ENet (Paszke et al., 2016) showed you could get an 18× speed improvement with 79× fewer parameters compared to SegNet, though it was aimed at general segmentation and wasn't designed with lanes in mind. ERFNet (Romera et al., 2018) pushed this direction with residual factorised convolutions, hitting 83 FPS on Cityscapes.

On the backbone front, MobileNetV3 (Howard et al., 2019) is especially relevant for us. It came out of hardware-aware Neural Architecture Search and is tuned specifically for mobile-class CPUs. The "Small" variant weighs in at roughly 2.5M parameters yet delivers surprisingly strong features for its size.

More recently, CFRNet (Bashree et al., 2025) achieved an impressive 259 FPS with just 1.57M parameters using a custom cascade-fusion block. But — and this matters when comparing against our work — CFRNet trains entirely from scratch, without any ImageNet pretrained weights. On small training sets like TuSimple's 3,626 images, we found that pretraining makes a real difference for convergence speed and final accuracy.

## 2.3 Attention Mechanisms for Segmentation

CBAM (Woo et al., 2018) has a pretty intuitive design. First, it figures out *which* feature channels are important through channel attention: the feature map gets globally average-pooled and max-pooled, both results go through a shared two-layer MLP, and the outputs are combined with sigmoid gating. Then spatial attention figures out *where* to focus: channel-wise average and max are concatenated, run through a 7×7 convolution, and passed through sigmoid.

The whole module adds very few parameters. What made CBAM appealing to us over alternatives — SE blocks just do channel attention, and self-attention is expensive — is that it produces explicit spatial attention maps you can actually look at. When you need to verify that your model is focusing on lane markings rather than, say, road edges or vehicle shadows, being able to visualize attention is enormously helpful.

## 2.4 Loss Functions for Imbalanced Segmentation

We ran into the class imbalance problem almost immediately. In a typical TuSimple image, lane pixels make up maybe 3 to 4 percent of the frame. Train with standard binary cross-entropy and the model figures out very quickly that predicting "background everywhere" gives it 96% accuracy. Obviously that's useless.

Focal Loss (Lin et al., 2017) was originally designed for object detection, but the idea transfers well. It down-weights pixels the model already classifies correctly — which are overwhelmingly background pixels — through a modulating factor $(1-p_t)^\gamma$. This forces the training to focus on the hard examples, which in our case are the lane pixels.

Dice Loss (Milletari et al., 2016) comes at the same problem from a different angle. Instead of working pixel by pixel, it directly optimizes the overlap between the predicted mask and the ground truth. It's inherently class-balanced because it treats the prediction and target as sets.

We ended up using both together, which Chapter 6 explains in detail.

## 2.5 Comparison of Recent Methods

The table below summarizes the methods that most influenced our design and their reported performance. We include our model at the bottom for easy reference.

| S.No. | Method | Year | Key Technique | Dataset | Performance |
|:-----:|:-------|:----:|:--------------|:--------|:------------|
| 1 | SCNN | 2018 | Spatial conv propagation | TuSimple | 96.53% Acc† |
| 2 | LaneNet | 2018 | Instance segmentation | TuSimple | 95.22% Acc† |
| 3 | ENet-SAD | 2019 | Self-attention distillation | TuSimple | 95.92% Acc† |
| 4 | ERFNet | 2018 | Residual factorised conv | Cityscapes | 83 FPS |
| 5 | CLRNet | 2022 | Cross-layer refinement, Line IoU | TuSimple+CULane | SOTA |
| 6 | CFRNet | 2025 | Cascade-fusion mobile block | TuSimple | 259 FPS |
| 7 | **Ours (MobileNetV3-CBAM-UNet)** | **2025** | **MobileNetV3 + CBAM-UNet + Focal-Dice** | **TuSimple** | **80.30% F1** |

*† denotes the TuSimple per-point accuracy metric, which differs from our pixel-level accuracy.*

---

# Chapter 3: Research Gaps

Going through the literature took a couple of weeks — reading papers, trying to reproduce results, figuring out what worked and what didn't. By the end, a pattern emerged. Certain problems keep showing up in this field, and not many people are tackling them head-on. The gaps we identified here aren't just academic curiosities; they directly shaped every design choice we made.

## 3.1 Computational Efficiency vs. Accuracy Trade-off

There's a pretty stark divide in the current landscape. On one end, you have models like SCNN, LaneNet, and CLRNet that post strong accuracy numbers but come with 20 to 50 million parameters. Deploying them on the kind of embedded hardware you'd actually find in a production vehicle? Not realistic without significant engineering effort. On the other end, lightweight models like ENet and ERFNet are fast enough, but they tend to top out at lower accuracy levels. Part of the problem is that they train from scratch and don't get the benefit of ImageNet features. Nobody seemed to have found a good middle ground — at least not for lane detection specifically.

## 3.2 Absence of Pretrained Lightweight Encoders in Lane Segmentation

This one caught us off guard. MobileNetV3-Small is arguably one of the best efficiency-vs-accuracy backbones out there right now, and it comes with ImageNet pretrained weights available right from torchvision. Yet when we searched the literature, we couldn't find a single paper that uses it as the encoder in a UNet-style decoder for lane segmentation. Let alone one that adds attention mechanisms in the decoder path. The closest work we found was Deng and Wu (2022), who used MobileNetV3 for simultaneous vehicle and lane detection — but they didn't use a UNet decoder and didn't include any attention mechanism.

## 3.3 Class Imbalance Not Addressed Systematically

Most lightweight lane detection papers either train with standard cross-entropy — which, as we discussed, is a bad choice when 95%+ of pixels are background — or they mention Focal Loss briefly without investigating whether pairing it with a region-based loss like Dice would help. In our early runs, the Focal-plus-Dice combination gave us a visible improvement. Yet we found no prior study that systematically evaluates this combination in the context of lightweight lane detection.

## 3.4 Interpretability Deficit

One of the first things Dr. Rani asked when we showed her our initial predictions was: "How do you know it's actually looking at the lane markings and not picking up on some other pattern?" Fair question. And most lightweight models can't answer it. They output a binary mask, and you either trust it or you don't. For anything even remotely safety-related, that level of opacity is unacceptable. We needed a way to peek inside the model and verify its reasoning — which is exactly what CBAM's spatial attention maps provide.

## 3.5 Lack of Systematic Ablation Studies

Another thing we noticed: papers in this space tend to propose a model, train it, and report the final number. Very few break down how much each component — augmentation strategy, loss function, attention module — actually contributes to the result. Without that kind of ablation, you can't tell whether the architecture itself matters or whether the gains are coming mostly from, say, a good augmentation pipeline. We committed early on to doing a proper ablation so that every claim in this thesis is backed by a controlled comparison.

---

# Chapter 4: Problem Statement

The fundamental tension in lane detection right now isn't hard to state: models that detect lanes well are too expensive to deploy on real hardware, and models cheap enough to deploy don't detect lanes well enough. Layered on top of this are domain-specific headaches — extreme class imbalance (lanes are maybe 3–4% of pixels), thin elongated structures that are easy to miss, and wildly unpredictable environmental conditions — that generic segmentation networks just aren't built to handle.

The question driving this thesis is:

> *Can we build a lane detection model with fewer than 5 million parameters that delivers competitive pixel-level accuracy and real-time inference speed, while also providing spatial attention visualizations that let us verify where the model is looking?*

We break this down into four sub-problems:

1. **Resource Constraint:** The accurate models in the literature (SCNN, LaneNet, CLRNet) all exceed 20M parameters. Running them on consumer-grade embedded hardware is impractical. We need a model under 5M parameters that still delivers a competitive F1-score on lane pixels.

2. **Class Imbalance:** When more than 95% of the pixels in an image are background, standard loss functions produce degenerate models that simply predict "no lane" everywhere. We need a loss formulation that explicitly forces the training to focus on the minority class while also maximizing segmentation overlap.

3. **Generalization:** TuSimple has roughly 3,600 training images, almost all of them clear-weather highway footage. A model trained naively on this data will overfit to those specific conditions. We need a principled augmentation strategy that exposes the model to a wider range of visual conditions during training.

4. **Interpretability:** For any safety-critical application, a "black box" model that spits out a mask without any explanation is insufficient. We need a mechanism — ideally built into the architecture — that lets us verify the model is attending to lane markings rather than exploiting some spurious correlation.

---

# Chapter 5: Objectives

With the gaps and sub-problems laid out above, we defined eight concrete objectives for this work:

1. To design and implement **MobileNetV3-CBAM-UNet**, a lightweight encoder–decoder architecture for binary lane segmentation that uses a pretrained MobileNetV3-Small backbone as the encoder.

2. To integrate **CBAM attention gates** in each decoder stage, allowing the network to selectively refine channel and spatial feature responses and focus them on lane-like structures.

3. To develop and evaluate a **Combined Focal-Dice loss function** that addresses class imbalance (through the Focal term) and directly optimizes segmentation overlap (through the Dice term), without adding any computational overhead during training.

4. To design a **physics-inspired data augmentation pipeline** that simulates real-world driving conditions — varying illumination, camera blur from rain or cheap lenses, and minor camera angle changes — and evaluate its impact on generalization.

5. To conduct a **systematic ablation study** with four model variants, each adding one component, so that the contribution of augmentation, loss function, and CBAM can be individually quantified on the TuSimple benchmark.

6. To evaluate the model's **computational efficiency** in terms of parameter count, inference speed (FPS), and GPU memory consumption (VRAM), and compare these numbers against state-of-the-art methods.

7. To generate and analyze **CBAM spatial attention maps** from multiple decoder stages, demonstrating that the model's attention aligns with lane marking locations and thus supports interpretability and safety validation.

8. To build a **CULane dataset pipeline** — including dataset loader, training script, and per-scenario evaluation — as a foundation for future cross-dataset generalization studies.

---

# Chapter 6: Proposed Methodology

The final architecture we settled on didn't happen in one shot. The broad direction — encoder-decoder with attention — was clear from the literature review. But which backbone to use, exactly where to place CBAM, how to balance the loss terms, what augmentation transforms to include — all of that required experimentation. This chapter describes the final design and the reasoning behind each choice.

## 6.1 Architecture: MobileNetV3-CBAM-UNet

![MobileNetV3-CBAM-UNet Architecture. Blue: MobileNetV3-Small encoder stages (E1–E4). Purple: Asymmetric UNet decoder stages (D1–D4). Dark blue: CBAM attention gates. Orange arcs: skip connections. Green: binary lane mask output.](figures/architecture.png)

The overall structure follows the UNet paradigm (Ronneberger et al., 2015) — an encoder that progressively downsamples the input, a decoder that upsamples back to the original resolution, and skip connections linking corresponding encoder and decoder stages. But we made several modifications to keep the model small and make it better suited for lane detection.

### 6.1.1 Encoder: MobileNetV3-Small

We chose MobileNetV3-Small (Howard et al., 2019) as the encoder after trying both MobileNetV2 and EfficientNet-B0 in preliminary experiments. MobileNetV3-Small gave us the best trade-off between inference speed and feature quality at our chosen input resolution of 256×512.

Internally, MobileNetV3-Small relies on depthwise separable convolutions and squeeze-and-excitation (SE) blocks. We extract feature maps at four spatial scales — strides 2, 4, 8, and 16 — to feed into the decoder through skip connections.

One thing that turned out to be really important: using pretrained ImageNet weights. Without them, convergence on TuSimple took roughly twice as many epochs, and the final accuracy was noticeably worse. With only ~3,600 training images, the model needs all the help it can get from transfer learning.

**Table 6.1: MobileNetV3-Small Encoder Stage Summary**

| Stage | Output Size | Channels | Stride | Block Type |
|:-----:|:-----------:|:--------:|:------:|:-----------|
| E1 | 128×256 | 16 | /2 | Conv + BN + HSwish |
| E2 | 64×128 | 24 | /4 | Bottleneck (bneck) |
| E3 | 32×64 | 48 | /8 | Bottleneck (bneck) |
| E4 | 16×32 | 576 | /16 | Bottleneck + SE |

### 6.1.2 Decoder: Asymmetric UNet

The decoder has four stages — D4 through D1 — that progressively upsample features back to the original 256×512 resolution. We call it "asymmetric" because the decoder channel widths are deliberately much narrower than what a standard UNet would use. This was a conscious decision to keep the parameter count down; the encoder already provides rich features, so the decoder doesn't need to match it in width.

Each decoder stage consists of:

- **Transposed convolution** (2×2, stride 2) for spatial upsampling
- **Skip-connection concatenation** from the corresponding encoder stage
- **Double convolution block**: two 3×3 convolutions, each followed by Batch Normalization and ReLU
- **CBAM attention gate** applied to the output features

A final 1×1 convolution maps the decoder output to a single-channel binary lane mask.

### 6.1.3 CBAM Attention Gates

We place a CBAM module after each decoder block. Why the decoder and not the encoder? Because the encoder is pretrained and frozen during the first few epochs of training. Inserting learnable attention modules into the encoder would mess with those pretrained representations before the decoder has had a chance to adapt. In the decoder, CBAM can learn to highlight lane-relevant features as spatial resolution increases — exactly when that selectivity matters most.

Each CBAM has two stages:

- **Channel Attention:** Global average-pooling and max-pooling are applied to the feature map. Each result passes through a shared two-layer MLP with a reduction ratio of 16, and the outputs are summed and gated through sigmoid. This tells the network which channels carry useful information for lane detection.

- **Spatial Attention:** Channel-wise average and max are concatenated into a 2-channel map, which is convolved with a 7×7 kernel and then passed through sigmoid. The output is a spatial attention map showing *where* the model is focusing. For lane images, these maps turn out to trace the lane markings with surprising clarity (see Section 7.6).

Across all four decoder stages, the CBAM modules together add only **11,400 parameters** — about 0.33% of the total model. The computational overhead is negligible, but the interpretability benefit is real.

## 6.2 Loss Function: Combined Focal-Dice

### 6.2.1 Focal Loss

Focal Loss (Lin et al., 2017) was originally designed for dense object detection, but it transfers naturally to our setting. The core idea is to down-weight the easy examples (mostly background pixels that the model already classifies correctly) so the training can concentrate on the hard ones — the lane pixels:

$$\mathcal{L}_{\text{focal}} = -\alpha (1 - p_t)^\gamma \log(p_t)$$

We used $\alpha = 0.25$ and $\gamma = 2.0$, following the values from the original paper. We tried a few other settings early on, but these defaults worked well enough that we stuck with them.

### 6.2.2 Dice Loss

Dice Loss (Milletari et al., 2016) directly optimizes the overlap between the predicted mask and the ground truth:

$$\mathcal{L}_{\text{dice}} = 1 - \frac{2 \sum p_i g_i + \epsilon}{\sum p_i + \sum g_i + \epsilon}$$

where $p_i$ are the predicted probabilities, $g_i$ are the ground-truth binary labels, and $\epsilon = 10^{-6}$ prevents division by zero.

### 6.2.3 Combined Loss

Our final training objective adds both terms:

$$\mathcal{L}_{\text{total}} = \mathcal{L}_{\text{focal}} + \lambda \cdot \mathcal{L}_{\text{dice}}, \quad \lambda = 0.5$$

Arriving at $\lambda = 0.5$ took some trial and error. Values higher than 0.5 caused gradient instability in the first few epochs — when the model's predictions are essentially random, the Dice denominator is tiny, and the gradients blow up. At 0.5, the Focal term dominates early training (when it matters most for class imbalance), and the Dice term kicks in later as predictions start to improve and the overlap signal becomes meaningful.

![Comparison of loss functions during training: Focal-only versus Combined Focal-Dice.](figures/loss_comparison.png)

## 6.3 Data Augmentation Pipeline

We designed a five-stage augmentation pipeline to simulate real-world driving conditions. Each transform is applied independently with its own probability, and geometric transforms (flip, rotation) are applied identically to both the image and its lane mask. Photometric transforms (color jitter, blur, gamma) are applied to the image only.

One mistake we made early on: accidentally applying color jitter to the mask too. That produced completely garbled training data and the model went nowhere for two days before we caught it. Lesson learned.

**Table 6.2: Data Augmentation Pipeline**

| Transform | Parameters | Probability | Simulates |
|:----------|:-----------|:-----------:|:----------|
| Horizontal Flip | — | 0.50 | Lane symmetry |
| Random Rotation | ±5° | 0.50 | Camera pitch/roll |
| Color Jitter | Brightness, contrast, HUE | 0.50 | Lighting variation |
| Gaussian Blur | Radius 0.5–1.5 | 0.30 | Rain / cheap cameras |
| Gamma Correction | $\gamma \in [0.7, 1.4]$ | 0.50 | Day/night/tunnel |

## 6.4 Training Configuration

**Table 6.3: MobileNetV3-CBAM-UNet Training Configuration**

| Parameter | Value |
|:----------|:------|
| Framework | PyTorch 2.x |
| Optimizer | AdamW (weight decay $10^{-4}$) |
| Learning Rate | $10^{-3}$ (initial) |
| LR Schedule | Cosine Annealing to $10^{-5}$ |
| Batch Size | 8 |
| Training Epochs | 20 |
| Input Resolution | 256×512 |
| Loss Function | Combined Focal-Dice ($\lambda = 0.5$) |
| GPU | NVIDIA RTX 3050 6 GB Laptop GPU |
| Training Time | ≈50 minutes |
| VRAM Usage | 982 MB / 6,440 MB (15.3%) |

Training took roughly 50 minutes on our RTX 3050 laptop — which, honestly, is pretty short for a segmentation model. The low VRAM usage meant we could keep other things running on the same machine without issues.

---

# Chapter 7: Experimental Results and Analysis

This chapter walks through everything we measured — from the ablation study and training dynamics to comparisons with other methods, hardware profiling, qualitative outputs, attention map analysis, and failure cases. We also compare Stage 3 (this work) against the Stage 2 VGG-UNet baseline to show where we gained and where we made trade-offs.

## 7.1 Transition from Stage 2 to Stage 3

A bit of context helps here. In Stage 2, we built a VGG-UNet model that reached 98.20% pixel accuracy on TuSimple. That sounds good on paper, but VGG16 carries 29.4 million parameters, the saved model was 112 MB, and training consumed over 3 GB of VRAM. Running it on anything less than a proper desktop GPU was out of the question. It also had no mechanism for showing us what it was paying attention to — it just produced a mask, take it or leave it.

Stage 3 set out to fix both problems:

- Replace VGG16 with **MobileNetV3-Small** — 8.6× fewer encoder parameters
- Add **CBAM attention gates** in the decoder for interpretability
- Switch from BCE + Dice to the **Combined Focal-Dice** loss for better class-imbalance handling
- Extend the augmentation pipeline with **gamma correction and Gaussian blur**
- Cut total parameters from **29.4M down to 3.4M** without giving up accuracy

## 7.2 Dataset Preparation

All experiments used the TuSimple lane detection dataset. It's not the biggest lane dataset available — CULane has about 130K images — but it's well-curated and remains the standard benchmark:

- **Training set:** 3,626 images from the official `train_set` split
- **Test set:** 2,782 images from `test_set`. All evaluation metrics we report are on this set
- **Input resolution:** Everything resized to 256×512 pixels — a common choice that balances detail and computation
- **Ground truth:** Binary lane masks generated from the polygon annotations provided with the dataset
- **Preprocessing:** Standard ImageNet normalization (mean = [0.485, 0.456, 0.406], std = [0.229, 0.224, 0.225])

## 7.3 Implementation Details

Everything was implemented in PyTorch. A few implementation decisions that affect reproducibility:

- **Encoder weights:** Loaded from `torchvision.models.mobilenet_v3_small` with `pretrained=True`. We freeze the encoder for the first 5 epochs, then unfreeze and fine-tune the whole network.
- **Decoder initialization:** Kaiming normal initialization for all decoder convolution layers. We tried Xavier initialization too, but Kaiming gave slightly more stable gradients in the first few epochs.
- **CBAM reduction ratio:** 16 for the channel attention MLP. We tested 8 and 32 as well; 16 was the sweet spot.
- **Classification threshold:** Sigmoid output thresholded at 0.5 for the final binary mask. We didn't tune this — 0.5 is the standard default and it worked fine.
- **Evaluation metrics:** Pixel accuracy, F1-score (treating lane as the positive class), and mean IoU, all computed on the full 2,782-image TuSimple test set.

## 7.4 Ablation Study

To understand what each design choice actually contributes — rather than just reporting the final number and calling it a day — we trained four model variants. Each one adds a single component on top of the previous variant. The results are below.

**Table 7.1: Ablation Study on TuSimple Test Set (2,782 images). Best results in bold.**

| Model Variant | CBAM | Loss | Aug | F1 (%) | mIoU (%) |
|:--------------|:----:|:----:|:---:|-------:|---------:|
| Baseline | ✗ | Focal | ✗ | 77.27 | 62.96 |
| + Augmentation | ✗ | Focal | ✓ | 79.69 | 66.24 |
| + Combined Loss (F+D) | ✗ | F+D | ✓ | 80.33 | 67.12 |
| **Full Model (Ours)** | **✓** | **F+D** | **✓** | **80.30** | **67.09** |

*Note: ✓ = enabled, ✗ = disabled. F+D = Combined Focal + Dice Loss.*

![Ablation study results chart showing progressive gains from each component.](figures/ablation_chart.png)

### 7.4.1 Key Findings from Ablation

**Augmentation is the single biggest lever.** Adding the five-transform pipeline boosted mIoU by **3.28 points** over the bare baseline. That's the largest gain from any single change in the entire study. It says something about TuSimple's training data — mostly clear-weather highway footage — that data augmentation alone produces more improvement than any architectural modification.

**The combined loss helps, and it's free.** Switching from Focal-only to Combined Focal-Dice added **+0.88 mIoU**. There's no additional compute cost here; it's purely a change in how the loss is calculated. The Dice term seems to provide a useful secondary gradient signal that helps tighten the predicted mask boundaries.

**CBAM doesn't improve the numbers on TuSimple — but that's not the full story.** The full model with CBAM scores 67.09% mIoU versus 67.12% without it. That's within noise. We suspect this is because TuSimple is "easy enough" that the decoder can already find the lanes without explicit spatial guidance. On a harder dataset like CULane — with shadows, nighttime scenes, and crowded traffic — we expect CBAM to make a measurable difference. Even on TuSimple, though, the spatial attention maps it produces (Section 7.6) are valuable for interpretability. Sometimes a component's worth isn't captured by a single metric.

## 7.5 Training Dynamics

![Training loss curve of MobileNetV3-CBAM-UNet on TuSimple over 20 epochs. Loss drops from 0.2504 (epoch 1) to 0.1061 (epoch 20) — a 57.6% reduction with smooth monotonic convergence.](figures/training_loss.png)

The loss curve was reassuring to watch. It drops from 0.2504 at epoch 1 to 0.1061 by epoch 20 — a 57.6% reduction — and it does so smoothly. No spikes, no oscillation. That's notable because Dice Loss has a reputation for causing gradient instability early in training (the denominator can be very small when predictions are mostly wrong). The fact that we saw none of that suggests our choice of $\lambda = 0.5$ is conservative enough to keep things stable.

The characteristic slowdown in later epochs is the Cosine Annealing schedule doing its job — gradually reducing the learning rate from $10^{-3}$ to $10^{-5}$. The model keeps improving right through epoch 20, though the gains get smaller. We could probably squeeze out a bit more by training for 30 or 40 epochs, but we didn't want to risk overfitting on such a small training set.

## 7.6 Comparison with State-of-the-Art

**Table 7.2: Comparison with State-of-the-Art Methods on TuSimple. † denotes per-point TuSimple accuracy metric. Bold: best among lightweight models.**

| Method | Params | FPS | F1 (%) | Acc (%) |
|:-------|:------:|:---:|-------:|--------:|
| SCNN (Pan et al., 2018)† | ~20M | ~7 | — | 96.53 |
| LaneNet (Neven et al., 2018)† | ~20M | 50 | — | 95.22 |
| ENet-SAD (Hou et al., 2019)† | ~0.9M | — | — | 95.92 |
| ERFNet (Romera et al., 2018) | ~2.1M | 83 | — | 91.50 |
| CFRNet (Bashree et al., 2025) | 1.57M | 259 | ~80† | — |
| VGG-UNet (Stage 2) | 29.4M | 68 | 95.0 | 98.20 |
| **MobileNetV3-CBAM-UNet (Ours)** | **3.4M** | **84** | **80.30** | **98.32** |

**An important caveat about metrics:** "Pixel accuracy" (what we report) and the "TuSimple per-point accuracy" (what SCNN and LaneNet report) are *different things*. Our 98.32% pixel accuracy counts every pixel in the image, including the ~95% that are background. That number is naturally high. SCNN's 96.53% is a per-point metric that only evaluates keypoint locations along each lane. The two are not directly comparable. Our F1-score of 80.30% — which is pixel-level and lane-class-specific — gives a much more honest picture of how well we actually detect lane pixels.

### 7.6.1 Key Observations

A few things stood out from this comparison:

- **8.6× smaller, slightly better pixel accuracy.** Going from 29.4M parameters (VGG-UNet) to 3.4M while pixel accuracy went from 98.20% to 98.32% was, honestly, a pleasant surprise. We expected to lose a bit of accuracy for the size reduction.

- **84 FPS is comfortably real-time.** The standard threshold for autonomous driving applications is 30 FPS. We're nearly three times above that. On a laptop GPU. Not a server.

- **VRAM usage is remarkably low.** 982 MB out of 6,440 MB available (15.3%). There's so much headroom that the model could likely run at higher input resolution or on much cheaper embedded GPUs without memory issues.

- **Versus CFRNet:** We're slower (84 vs. 259 FPS) and larger (3.4M vs. 1.57M parameters). But CFRNet doesn't use pretrained weights, doesn't include an ablation study, and offers no attention-based interpretability. These are important trade-offs, not simple losses.

- **Versus SCNN and LaneNet:** We use about 6× fewer parameters and run at much higher speed, with a competitive lane-class F1-score.

## 7.7 Hardware Efficiency Profile

**Table 7.3: Hardware Efficiency of MobileNetV3-CBAM-UNet on RTX 3050 6 GB**

| Property | Value |
|:---------|:------|
| Total Parameters | 3,416,873 |
| CBAM Parameter Overhead | 11,400 (0.33%) |
| GPU VRAM Usage (batch=8) | 982 MB / 6,440 MB (15.3%) |
| Inference Speed (batch=4) | 84 FPS at 256×512 |
| Training Time (20 epochs) | ≈50 minutes |
| Input Resolution | 256×512 |
| Model File Size | ≈13 MB |

What struck us most about these numbers is the VRAM headroom. Using only 15% of a 6 GB GPU leaves enough room to either bump the input resolution to 480×854 (which might help with far-field lane detection) or deploy the model on cheaper embedded platforms like the Jetson Nano or Xavier NX without worrying about memory limits.

The model file itself is about 13 MB. Compare that to VGG-UNet's 112 MB. For over-the-air updates or storage-constrained embedded devices, that difference matters.

## 7.8 Qualitative Results

![Qualitative lane detection results on TuSimple test images. Row 1: Input images. Row 2: Model predictions (green overlay). Row 3: Ground truth annotations (orange overlay). The model successfully detects multiple lanes with sharp boundaries under varying vehicle densities and viewing distances.](figures/qualitative_results.png)

We deliberately selected images from across the test set to show a range of scenarios, not just the best-looking ones. Some observations from the qualitative results:

- The model picks up multiple lanes per image (typically 2–4) without confusing adjacent markings
- Both nearby (thick in the image) and distant (thin) lane markings get detected, though the far-field ones are noisier, as you'd expect
- When vehicles partially block a lane marking, the model usually fills in the gap correctly — it appears to be learning some degree of lane continuity
- Comparing the green predicted overlay against the orange ground truth, alignment is quite close in most images

## 7.9 CBAM Attention Map Visualization

![CBAM spatial attention maps extracted at three decoder scales (Dec-4, Dec-2, Dec-1) for three test images. Brighter (yellow) regions indicate higher attention weight. The mid-scale (Dec-2) maps clearly highlight lane marking positions.](figures/attention_maps.png)

We extracted attention maps from three of the four decoder stages to see what happens at different spatial resolutions. What the maps reveal is genuinely interesting:

- **Decoder-4** (coarsest scale, stride/16): Attention is broad. It mostly highlights the road surface in general, which makes sense — at 16×32 resolution, the model can't distinguish individual lane markings.

- **Decoder-2** (mid-scale, stride/4): This is where things get interesting. The bright yellow regions in the attention map trace the lane markings quite precisely. Seeing this was an "aha" moment for us — it confirmed that CBAM was doing what we'd hoped, directing the decoder's focus to thin elongated structures. This is the scale where spatial selectivity seems to matter most.

- **Decoder-1** (finest scale, stride/2): Attention becomes fairly uniform. By this point, the features have already been refined enough by the earlier stages that the final 1×1 convolution can handle boundary prediction without much spatial guidance.

From a practical standpoint, being able to show these visualizations matters more than the small metric impact. If this model were ever deployed in a real vehicle, regulators and safety engineers would want to know *why* the model made a particular prediction, not just *what* it predicted. The attention maps give them that.

## 7.10 Failure Case Analysis

![Failure case analysis on TuSimple test images (lowest IoU samples). Green = model prediction, Orange = ground truth. Typical failure modes include lane merging/branching, vehicle occlusion, and low-contrast markings.](figures/failure_cases.png)

No model is perfect, and we think it's important to be transparent about failure modes. We sorted all test images by IoU and examined the worst-performing ones. Three patterns kept repeating:

- **Merging and branching lanes:** At highway on-ramps and exits — where one lane splits into two or two lanes merge — the model tends to predict a blob instead of tracking the separate paths. This is likely because TuSimple's training set has very few examples of these scenarios.

- **Occlusion by vehicles:** When a car or truck sits right on top of a lane marking, the model simply can't see the paint and doesn't predict anything there. This is partly expected — you can't detect what's invisible — but it's still a practical limitation.

- **Faded markings:** Worn-out paint that barely contrasts against the road surface leads to missed detections. Our gamma correction augmentation helps a bit with low-contrast situations, but it can't fully compensate when the marking is nearly invisible even to human eyes.

All three failure patterns point toward the need for evaluation on CULane, which specifically includes test scenarios for night driving, shadows, crowded traffic, and no-line conditions.

## 7.11 Comparison: Stage 2 vs. Stage 3

**Table 7.4: Detailed Comparison: VGG-UNet (Stage 2) vs. MobileNetV3-CBAM-UNet (Stage 3)**

| Aspect | Stage 2: VGG-UNet | Stage 3: MobileNetV3-CBAM-UNet |
|:-------|:-------------------|:-------------------------------|
| Encoder | VGG16 (ImageNet) | MobileNetV3-Small (ImageNet) |
| Attention | Implicit (skip-conn.) | Explicit CBAM gates |
| Loss Function | BCE + Dice | Focal + Dice (Combined) |
| Augmentation | Basic (flip, rotation) | Extended (+gamma, +Gaussian blur) |
| Parameters | 29.4M | **3.4M (8.6× smaller)** |
| Model Size | 112 MB | **≈13 MB** |
| Pixel Accuracy | 98.20% | **98.32%** |
| F1-Score | 95.0%* | 80.30%† |
| mIoU | 79.0%* | 67.09%† |
| FPS | 68 | **84** |
| VRAM Usage | ~3.2 GB | **982 MB (15.3%)** |
| Ablation Study | No | **Yes (4 variants)** |
| Attention Maps | No | **Yes (CBAM)** |
| Interpretability | None | **Full (attention viz)** |

*\* Stage 2 F1 and IoU refer to per-image validation metrics on TuSimple validation split (not the 2,782-image test set).*
*† Stage 3 metrics evaluated on the full TuSimple test set (2,782 images), pixel-level.*

The F1 and mIoU numbers look like a step backward if you compare them at face value. But the comparison isn't apples to apples. Stage 2 metrics were computed per-image on a validation split, while Stage 3 metrics are pixel-level on the full test set. The pixel accuracy — which is computed the same way in both cases — actually improved slightly. And the model is nearly 9 times smaller, almost 25% faster, and uses a third of the GPU memory. The addition of CBAM-based interpretability is, we believe, a qualitative improvement that doesn't show up in any of these numbers but matters a great deal for real-world deployment.

---

# Chapter 8: Conclusion and Future Scope

## 8.1 Conclusion

Looking back at what we set out to accomplish and what we ended up with, we're satisfied. The central question — can a model under 5 million parameters handle lane detection competitively on standard benchmarks? — has been answered. On TuSimple, at least, the answer is yes.

Here's what this thesis produced:

- **A much smaller model that works.** MobileNetV3-CBAM-UNet brings the parameter count from 29.4M (Stage 2's VGG-UNet) down to 3.4M — an 8.6× reduction. Pixel accuracy actually went up slightly, from 98.20% to 98.32%.

- **A loss function that handles imbalance properly.** The Combined Focal-Dice loss added +0.88 mIoU over Focal Loss alone, at zero additional compute cost. It turned out that having both a pixel-level focusing mechanism and a region-level overlap term gives better gradients than either alone.

- **Augmentation as the biggest lever.** The five-transform pipeline contributed +3.28 mIoU over the bare baseline — more than any architectural change we made. This says something important about how narrow TuSimple's training distribution is, and why augmentation is not optional for this kind of work.

- **A proper ablation.** Four model variants, each adding one component, with results that let us trace exactly where each improvement comes from. No hand-waving.

- **Real-time on a laptop.** 84 FPS on an RTX 3050, consuming under 1 GB of VRAM. Not some hypothetical benchmark on a server-class GPU — actual numbers on the machine sitting on our desk.

- **Interpretability through attention maps.** The CBAM spatial attention maps clearly show the model focusing on lane markings at the mid-scale decoder stages. For safety-critical applications, this visibility into the model's reasoning is arguably as important as the accuracy numbers.

- **Honest failure analysis.** We documented the three main ways the model fails — merging lanes, occlusion, and faded markings — because pretending a model has no weaknesses doesn't help anyone.

- **CULane pipeline ready.** Dataset loader, training script, and per-scenario evaluation module are written and tested. The foundation for cross-dataset experiments is in place.

## 8.2 Contributions

The main contributions of this work can be summarized as:

1. A novel lightweight lane segmentation architecture (MobileNetV3-CBAM-UNet) that achieves competitive accuracy with 8.6× fewer parameters than existing approaches.

2. The first systematic study of Combined Focal-Dice loss in the context of lightweight lane detection, with ablation results showing its effectiveness.

3. An interpretable lane detection pipeline with built-in CBAM spatial attention visualization, enabling safety validation of model predictions.

4. A thorough ablation study that independently quantifies the contribution of augmentation (+3.28 mIoU), combined loss (+0.88 mIoU), and attention mechanisms on the TuSimple benchmark.

## 8.3 Future Work

Several directions are worth pursuing beyond what we've done:

1. **CULane Cross-Dataset Evaluation.** The code is ready — custom dataset loader, training script, per-scenario evaluation module. What's left is downloading the data (~40 GB, 133,235 images), fine-tuning the model, and evaluating per-scenario: shadow, night, no-line, curve, crossroad, arrow, dazzle, crowd. Target: F1-score >70% on CULane test set.

2. **MobileNetV3-Large Scalability Study.** The "Large" variant has ~5.4M parameters — still under 10M and well within the "lightweight" category. Based on the ImageNet accuracy gap, we'd expect roughly +1–2 mIoU, but that needs experimental verification.

3. **Multi-Class Lane Instance Segmentation.** Extending beyond binary segmentation to distinguish individual lane instances (left, center, right) and marking types (solid, dashed, double solid) would make the model more useful for actual planning modules.

4. **Embedded Deployment Optimization.** ONNX export for hardware-agnostic deployment. TensorRT optimization for Jetson Xavier NX. INT8 quantization to further shrink model size and inference time. Testing on Jetson Nano (4 GB) and Jetson Xavier NX for actual embedded FPS numbers.

5. **Higher Resolution Inference.** We're only using 15% of the GPU's memory, so there's room to try larger input resolutions. Going from 256×512 to 480×854 would give the model much more detail for far-field lane markings — the ones that are thinnest and hardest to detect. Whether that actually helps mIoU or just slows things down is an open question.

**Table 8.1: Research Goals and Target Metrics**

| Goal | Current | Target |
|:-----|:--------|:-------|
| TuSimple F1-Score | 80.30% | — (achieved) |
| TuSimple mIoU | 67.09% | — (achieved) |
| CULane F1-Score | Pipeline ready | >70% |
| Model Parameters | 3.4M | <5M (achieved) |
| Inference Speed | 84 FPS | >30 FPS (achieved) |
| VRAM Usage | 982 MB | <2 GB (achieved) |
| Jetson Xavier FPS | TBD | >20 FPS |

The broader takeaway from this thesis, we think, is that you don't necessarily need a 20-million-parameter model to detect lanes on the road. With the right combination of a lightweight pretrained backbone, a loss function tailored to the class imbalance problem, and a well-designed augmentation strategy, competitive results are achievable on hardware that most students and small research labs can actually afford. The question now is whether this holds up on CULane's much harder scenarios — and that's what comes next.

---

# References

1. Pan, X., Shi, J., Luo, P., Wang, X., & Tang, X. (2018). Spatial as deep: Spatial CNN for traffic scene understanding. *Proceedings of the AAAI Conference on Artificial Intelligence*, 32(1). https://doi.org/10.1609/aaai.v32i1.12283

2. Neven, D., De Brabandere, B., Georgoulis, S., Proesmans, M., & Van Gool, L. (2018). Towards end-to-end lane detection: An instance segmentation approach. *IEEE Intelligent Vehicles Symposium (IV)*, pp. 286–291. https://doi.org/10.1109/IVS.2018.8500547

3. Hou, Y., Ma, Z., Liu, C., & Loy, C. C. (2019). Learning lightweight lane detection CNNs by self attention distillation. *ICCV*, pp. 1013–1021. https://doi.org/10.1109/ICCV.2019.00110

4. Romera, E., Alvarez, J. M., Bergasa, L. M., & Arroyo, R. (2018). ERFNet: Efficient residual factorized ConvNet for real-time semantic segmentation. *IEEE Transactions on Intelligent Transportation Systems*, 19(1), 263–272. https://doi.org/10.1109/TITS.2017.2750080

5. Paszke, A., Chaurasia, A., Kim, S., & Culurciello, E. (2016). ENet: A deep neural network architecture for real-time semantic segmentation. *arXiv preprint arXiv:1606.02147*. https://arxiv.org/abs/1606.02147

6. Howard, A., Sandler, M., Chu, G., Chen, L.-C., Chen, B., Tan, M., ... & Adam, H. (2019). Searching for MobileNetV3. *ICCV*, pp. 1314–1324. https://doi.org/10.1109/ICCV.2019.00140

7. Woo, S., Park, J., Lee, J.-Y., & Kweon, I. S. (2018). CBAM: Convolutional block attention module. *ECCV*, pp. 3–19. https://doi.org/10.1007/978-3-030-01234-2_1

8. Lin, T.-Y., Goyal, P., Girshick, R., He, K., & Dollár, P. (2017). Focal loss for dense object detection. *ICCV*, pp. 2980–2988. https://doi.org/10.1109/ICCV.2017.324

9. Milletari, F., Navab, N., & Ahmadi, S.-A. (2016). V-Net: Fully convolutional neural networks for volumetric medical image segmentation. *3DV*, pp. 565–571. https://doi.org/10.1109/3DV.2016.79

10. Ronneberger, O., Fischer, P., & Brox, T. (2015). U-Net: Convolutional networks for biomedical image segmentation. *MICCAI*, pp. 234–241. https://doi.org/10.1007/978-3-319-24574-4_28

11. Zheng, T., Huang, Y., Liu, Y., Tang, W., Yang, Z., Cai, D., & He, X. (2022). CLRNet: Cross layer refinement network for lane detection. *CVPR*, pp. 898–907. https://doi.org/10.1109/CVPR52688.2022.00097

12. Tabelini, L., Berriel, R., Paixão, T. M., Badue, C., De Souza, A. F., & Oliveira-Santos, T. (2021). LaneATT: Keep your eyes on the lane: Real-time attention-guided lane detection. *CVPR*, pp. 294–302. https://doi.org/10.1109/CVPR46437.2021.00036

13. Qin, Z., Zhang, P., Li, X., Wu, Y., Xu, C., & Yao, L. (2022). Ultra fast deep lane detection with hybrid anchor driven ordinal classification. *IEEE TPAMI*. https://doi.org/10.1109/TPAMI.2022.3143097

14. Bashree, N., Islam, N., Habibur Rahman, S. M., Jahan, C. S., & Wahid, Z. (2025). CFRNet: A Cascade Fusion and Refinement Network for real-time lane detection. *CAAI Transactions on Intelligence Technology*. https://doi.org/10.1049/cit2.12415

15. Deng, H., & Wu, T. (2022). Simultaneous vehicle and lane detection using MobileNetV3 for autonomous driving. *Sensors*, 22(11), 4124. https://doi.org/10.3390/s22114124

16. Rani, R., Kumar, P., Singh, M., & Sharma, A. (2024). Deep learning architectures for autonomous driving: A comprehensive survey and future directions. *ACM Computing Surveys*, 56(8), 1–38. https://doi.org/10.1145/3631472

---

# Publications

1. A. Patel, R. Rani, "Lightweight Lane Detection Using MobileNetV3-CBAM-UNet with Combined Focal-Dice Loss," *2nd International Conference on Power and Intelligent Control Systems (PICS-2026), Paper ID: 364*, NIT Hamirpur, India, May 2026. **[Submitted]**

---
