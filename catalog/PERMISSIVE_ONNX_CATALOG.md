# Permissive-License ONNX Computer Vision Catalog

Curated by **OPTIVIZDATA Inc.** as a public engineering reference alongside [OptivizVision](https://optivizdata.com/cv-solution).

> **Important Legal & Licensing Notice:** This catalog is provided for informational reference only and does **not** constitute legal advice or a warranty of commercial suitability. OPTIVIZDATA Inc. does not host or redistribute third-party model weights. Each entry reflects the upstream license declared by its publisher (Apache-2.0, MIT, or BSD-3-Clause) at the time of cataloging. Before commercial or production use, you must independently verify upstream code licenses, model weight licenses, and underlying training-dataset terms (such as COCO or ImageNet) with your own legal counsel.

- **Cataloged models:** 35
- **Task families:** 10
- **Declared upstream licenses included:** Apache-2.0, MIT, BSD-3-Clause
- **Interactive trial:** Test multi-stage CV pipelines on your own sample images at [cv.optivizdata.com/app](https://cv.optivizdata.com/app).

## Task Families

| Task Family | Models |
| :--- | ---: |
| [classification_and_vlm](#classification-and-vlm) | 7 |
| [depth_estimation](#depth-estimation) | 2 |
| [face_and_plate_detection](#face-and-plate-detection) | 2 |
| [instance_segmentation](#instance-segmentation) | 1 |
| [object_detection](#object-detection) | 13 |
| [ocr](#ocr) | 3 |
| [open_vocab_detection](#open-vocab-detection) | 2 |
| [pose_estimation](#pose-estimation) | 2 |
| [promptable_segmentation](#promptable-segmentation) | 2 |
| [semantic_segmentation](#semantic-segmentation) | 1 |

## classification_and_vlm

| Model ID | Family (Year) | Declared Upstream License | Input | Size (MB) | Notes & Hardware Caveats | Upstream Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `clip_vit_b32_dual` | CLIP (2021) | MIT | 224 | 335.4 | Image embeddings for visual similarity / retrieval / dedup (caller-side NN search) | [Upstream ONNX](https://huggingface.co/Xenova/clip-vit-base-patch32/resolve/main/onnx/vision_model.onnx) |
| `florence2_base_ft` | Florence-2 (2024) | MIT | 768 | 370.1 | Natural-language image captioning (alt-text, indexing) | [Upstream ONNX](https://huggingface.co/onnx-community/Florence-2-base/resolve/main/onnx/decoder_model.onnx) |
| `mobilenetv2_imagenet` | MobileNet (2018) | Apache-2.0 | 224 | 13.3 | Whole-image classification (scene / object category) on a CPU | [Upstream ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/image_classification_mobilenet/image_classification_mobilenetv2_2022apr.onnx) |
| `mobilenetv3_small_imagenet` | MobileNet (2019) | BSD-3-Clause | 224 | 9.7 | Ultra-low-latency classification on weak CPUs / microcontroller-class hardware | [Upstream ONNX](https://huggingface.co/onnx-community/mobilenetv3_small_100.lamb_in1k/resolve/main/onnx/model.onnx) |
| `ppresnet50_imagenet` | ResNet (2022) | Apache-2.0 | 224 | 97.8 | A higher-accuracy whole-image classifier than mobilenetv2_imagenet when CPU latency allows | [Upstream ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/image_classification_ppresnet/image_classification_ppresnet50_2022jan.onnx) |
| `siglip2_base_patch16_224_dual` | SigLIP (2025) | Apache-2.0 | 224 | 354.6 | Stronger image embeddings than CLIP-B/32 for visual similarity / retrieval / dedup (multilingual-trained, 2025 SOTA dual encoder) | [Upstream ONNX](https://huggingface.co/onnx-community/siglip2-base-patch16-224-ONNX/resolve/main/onnx/vision_model.onnx) |
| `swin_tiny_imagenet` | Swin (2021) | MIT | 224 | - | A transformer-architecture classification baseline at 224px; Transformer -- slightly heavier than a same-accuracy CNN on CPU | [Upstream ONNX](https://huggingface.co/Xenova/swin-tiny-patch4-window7-224/resolve/main/onnx/model.onnx) |

## depth_estimation

| Model ID | Family (Year) | Declared Upstream License | Input | Size (MB) | Notes & Hardware Caveats | Upstream Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `depth_anything_v2_small` | Depth-Anything (2024) | Apache-2.0 | 518 | 94.5 | Monocular depth maps -- 3-D-ish scene understanding, background blur/bokeh, obstacle proximity, novel-view tricks; Only the Small variant is declar... | [Upstream ONNX](https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx) |
| `midas_small` | MiDaS (2021) | MIT | 256 | 63.7 | Lightweight relative-depth on CPU/edge when Depth-Anything-V2 is too heavy; DirectML-incompatible: DirectML EP depth values diverge from CPU (pears... | [Upstream ONNX](https://github.com/isl-org/MiDaS/releases/download/v2_1/model-small.onnx) |

## face_and_plate_detection

| Model ID | Family (Year) | Declared Upstream License | Input | Size (MB) | Notes & Hardware Caveats | Upstream Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `license_plate_detection_yunet` | YuNet (2023) | MIT | 320 | 4.0 | ANPR / license-plate localisation; tollgate, parking, traffic analytics | [Upstream ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/license_plate_detection_yunet/license_plate_detection_lpd_yunet_2023mar.onnx) |
| `yunet_face_detection` | YuNet (2023) | MIT | 640 | 0.2 | Tiny, fast face detection with 5-point landmarks -- the light, license-clean default for detect.face_detect_onnx | [Upstream ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx) |

## instance_segmentation

| Model ID | Family (Year) | Declared Upstream License | Input | Size (MB) | Notes & Hardware Caveats | Upstream Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `maskrcnn_resnet50_coco` | Mask R-CNN (2017) | BSD-3-Clause | 800 | 169.7 | Per-instance masks with the highest accuracy -- the canonical two-stage instance segmenter | [Upstream ONNX](https://media.githubusercontent.com/media/onnx/models/main/validated/vision/object_detection_segmentation/mask-rcnn/model/MaskRCNN-12.onnx) |

## object_detection

| Model ID | Family (Year) | Declared Upstream License | Input | Size (MB) | Notes & Hardware Caveats | Upstream Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `detr_resnet50_coco` | DETR (2020) | Apache-2.0 | 800 | 159.1 | Transformer-based set-prediction detection (no anchor NMS needed) | [Upstream ONNX](https://huggingface.co/Xenova/detr-resnet-50/resolve/main/onnx/model.onnx) |
| `dfine_m_coco` | D-FINE (2024) | Apache-2.0 | 640 | - | A balanced 2024 detector -- better accuracy than dfine_s_coco at moderate cost; DirectML-incompatible: DirectML EP disagrees with CPU (argmax_agree... | [Upstream ONNX](https://huggingface.co/onnx-community/dfine_m_coco-ONNX/resolve/main/onnx/model.onnx) |
| `dfine_s_coco` | D-FINE (2024) | Apache-2.0 | 640 | 39.6 | 2024 SOTA-class small detector -- D-FINE-S beats most YOLO-S at similar latency, Apache-licensed; DirectML-incompatible: DirectML EP disagrees with... | [Upstream ONNX](https://huggingface.co/onnx-community/dfine_s_coco-ONNX/resolve/main/onnx/model.onnx) |
| `faster_rcnn_resnet50_coco` | Faster R-CNN (2017) | BSD-3-Clause | 800 | 168.5 | Accuracy over speed -- two-stage detection with a high-quality RPN | [Upstream ONNX](https://media.githubusercontent.com/media/onnx/models/main/validated/vision/object_detection_segmentation/faster-rcnn/model/FasterRCNN-12.onnx) |
| `mediapipe_palm_detect` | MediaPipe (2023) | Apache-2.0 | 192 | 3.7 | Upstream palm/hand detection feeding the existing mediapipe_hand_21kpt keypoint model | [Upstream ONNX](https://huggingface.co/opencv/palm_detection_mediapipe/resolve/main/palm_detection_mediapipe_2023feb.onnx) |
| `nanodet_plus_m_coco` | NanoDet (2021) | Apache-2.0 | 320 | - | Edge / embedded CPU deployment (Pi, Jetson Nano) | [Upstream ONNX](https://github.com/RangiLyu/nanodet/releases/download/v1.0.0-alpha-1/nanodet-plus-m_320.onnx) |
| `person_detection_mediapipe` | MediaPipe (2023) | Apache-2.0 | 224 | - | Lightweight person detection for single/few-person scenes (fitness, AR, presence) | [Upstream ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/person_detection_mediapipe/person_detection_mediapipe_2023mar.onnx) |
| `rtdetr_r101_coco` | RT-DETR (2023) | Apache-2.0 | 640 | - | Highest-accuracy real-time detection when a GPU is available; Large (~280 MB) -- GPU-class only; ~1 s/frame on CPU | [Upstream ONNX](https://huggingface.co/onnx-community/rtdetr_r101vd/resolve/main/onnx/model.onnx) |
| `rtdetr_r18_coco` | RT-DETR (2023) | Apache-2.0 | 640 | 78.7 | General-purpose object detection on 80 COCO classes | [Upstream ONNX](https://huggingface.co/onnx-community/rtdetr_r18vd/resolve/main/onnx/model.onnx) |
| `rtdetr_r50_coco` | RT-DETR (2023) | Apache-2.0 | 640 | 167.3 | Higher-accuracy object detection when you have a GPU | [Upstream ONNX](https://huggingface.co/onnx-community/rtdetr_r50vd/resolve/main/onnx/model.onnx) |
| `rtdetrv2_r18_coco` | RT-DETR (2024) | Apache-2.0 | 640 | - | A 2024 RT-DETR refresh -- strong small-object recall, anchor-free, no NMS | [Upstream ONNX](https://huggingface.co/onnx-community/rtdetr_v2_r18vd-ONNX/resolve/main/onnx/model.onnx) |
| `yolox_s_coco` | YOLOX (2021) | Apache-2.0 | 640 | 34.2 | Anchor-free object detection with a strong speed/accuracy tradeoff | [Upstream ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/object_detection_yolox/object_detection_yolox_2022nov.onnx) |
| `yolox_tiny_coco` | YOLOX (2021) | Apache-2.0 | 416 | - | Tiny Apache-2.0 detector for CPU/edge -- the smaller sibling of the verified yolox_s_coco | [Upstream ONNX](https://github.com/Megvii-BaseDetection/YOLOX/releases/download/0.1.1rc0/yolox_tiny.onnx) |

## ocr

| Model ID | Family (Year) | Declared Upstream License | Input | Size (MB) | Notes & Hardware Caveats | Upstream Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `crnn_en_opencv_zoo` | CRNN (2021) | Apache-2.0 | 0 | 32.3 | End-to-end OCR fallback when PaddleOCR-en's charset/encoding doesn't match a customer's text (e.g. all-lowercase domain like book scans) | [Upstream ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/text_recognition_crnn/text_recognition_CRNN_EN_2021sep.onnx) |
| `paddleocr_en_v4_rec_mobile` | PaddleOCR (2024) | Apache-2.0 | 0 | 7.3 | End-to-end OCR after detect.text_detect_onnx (paired with db_text_detection_ic15 or similar) | [Upstream ONNX](https://www.modelscope.cn/models/RapidAI/RapidOCR/resolve/v3.8.0/onnx/PP-OCRv4/rec/en_PP-OCRv4_rec_mobile.onnx) |
| `ppocrv3_det_opencv_zoo` | DBNet (2020) | Apache-2.0 | 736 | - | Locating text regions in natural images / documents / signage / receipts (pre-OCR step) | [Upstream ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/text_detection_ppocr/text_detection_cn_ppocrv3_2023may.onnx) |

## open_vocab_detection

| Model ID | Family (Year) | Declared Upstream License | Input | Size (MB) | Notes & Hardware Caveats | Upstream Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `grounding_dino_tiny` | Grounding-DINO (2023) | Apache-2.0 | 800 | 194.4 | Strong zero-shot detection (better COCO-zeroshot AP than OWLv2); phrase-grounding ('the man in the red shirt'); Large + slow on CPU; GPU recommended | [Upstream ONNX](https://huggingface.co/onnx-community/grounding-dino-tiny-ONNX/resolve/main/onnx/model_quantized.onnx) |
| `owlv2_base_patch16` | OWL-ViT (2023) | Apache-2.0 | 960 | 585.9 | Detecting arbitrary object categories by text prompt without retraining -- 'find the red backpack', long-tail / novel classes, zero-shot; Large (~6... | [Upstream ONNX](https://huggingface.co/Xenova/owlv2-base-patch16-ensemble/resolve/main/onnx/model.onnx) |

## pose_estimation

| Model ID | Family (Year) | Declared Upstream License | Input | Size (MB) | Notes & Hardware Caveats | Upstream Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `mediapipe_hand_21kpt` | MediaPipe (2023) | Apache-2.0 | 224 | 3.9 | Single-hand keypoints via detect.keypoint_detect_onnx decode=mediapipe (sign-language demos, gesture recognition, AR/VR); Tiny (~4 MB) -- fast on CPU | [Upstream ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/handpose_estimation_mediapipe/handpose_estimation_mediapipe_2023feb.onnx) |
| `mediapipe_pose_33kpt` | MediaPipe (2023) | Apache-2.0 | 256 | 5.3 | Single-person body keypoints via detect.keypoint_detect_onnx decode=mediapipe | [Upstream ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/pose_estimation_mediapipe/pose_estimation_mediapipe_2023mar.onnx) |

## promptable_segmentation

| Model ID | Family (Year) | Declared Upstream License | Input | Size (MB) | Notes & Hardware Caveats | Upstream Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `efficientsam_ti` | SAM (2023) | Apache-2.0 | 1024 | 39.4 | Promptable cutout (click a point / draw a box -> mask); detect-then-segment using bboxes as prompts | [Upstream ONNX](https://github.com/labelmeai/efficient-sam/releases/download/onnx-models-20231225/efficient_sam_vitt.onnx) |
| `sam_vit_b` | SAM (2023) | Apache-2.0 | 1024 | 15.8 | Battle-tested promptable segmentation under a permissive licence (the original SAM ViT-B) | [Upstream ONNX](https://huggingface.co/Xenova/sam-vit-base/resolve/main/onnx/prompt_encoder_mask_decoder.onnx) |

## semantic_segmentation

| Model ID | Family (Year) | Declared Upstream License | Input | Size (MB) | Notes & Hardware Caveats | Upstream Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `pphumanseg_human_seg` | PP-HumanSeg (2022) | Apache-2.0 | 192 | 5.9 | Person/background segmentation -- virtual backgrounds, person-cutout, presence masks | [Upstream ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/human_segmentation_pphumanseg/human_segmentation_pphumanseg_2023mar.onnx) |

---

Need help evaluating, composing, and deploying ONNX models on your own CPU or CUDA hardware?
- Try the online agent: https://cv.optivizdata.com/app
- Explore OptivizVision: https://optivizdata.com/cv-solution
- Read our anonymized weld inspection case study: https://optivizdata.com/case-studies/weld-inspection
