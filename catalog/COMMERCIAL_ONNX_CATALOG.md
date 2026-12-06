# License-Clean Commercial ONNX Computer Vision Catalog

Curated by **OPTIVIZDATA Inc.** as part of [OptivizVision](https://optivizdata.com/cv-solution).

- **Verified permissive models:** 62
- **Task families:** 21
- **Licensing policy:** Apache-2.0, MIT, BSD, and MPL-2.0 only. **No GPL, AGPL, or CC-BY-NC weights.**
- **Interactive trial:** Test multi-stage CV pipelines on your own images at [cv.optivizdata.com/app](https://cv.optivizdata.com/app).

## Task Families

| Task Family | Verified Models |
| :--- | ---: |
| [anomaly_detection](#anomaly-detection) | 1 |
| [classification](#classification) | 7 |
| [depth_estimation](#depth-estimation) | 2 |
| [face_attribute](#face-attribute) | 1 |
| [face_detection](#face-detection) | 2 |
| [face_recognition](#face-recognition) | 1 |
| [head_pose_estimation](#head-pose-estimation) | 1 |
| [image_captioning](#image-captioning) | 1 |
| [image_restoration](#image-restoration) | 1 |
| [image_text_embedding](#image-text-embedding) | 2 |
| [instance_segmentation](#instance-segmentation) | 1 |
| [low_light_enhancement](#low-light-enhancement) | 1 |
| [object_detection](#object-detection) | 17 |
| [open_vocab_detection](#open-vocab-detection) | 2 |
| [pose_estimation](#pose-estimation) | 9 |
| [promptable_segmentation](#promptable-segmentation) | 4 |
| [reid](#reid) | 1 |
| [semantic_segmentation](#semantic-segmentation) | 2 |
| [super_resolution](#super-resolution) | 1 |
| [text_detection](#text-detection) | 2 |
| [text_recognition](#text-recognition) | 3 |

## anomaly_detection

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `patchcore_wrn50_synthetic_starter` | PatchCore (2026) | Apache-2.0 | 256 | 133.2 | Industrial defect / surface-anomaly screening on a stable inspection line (PatchCore needs a customer-specific 'normal' reference set) | [ONNX](https://github.com/OPTIVIZDATA/optiviz-model-weights/releases/download/v2.0.0-models/patchcore_wrn50_synthetic_starter.onnx) |

## classification

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `efficientnetv2_s_imagenet` | EfficientNet (2021) | Apache-2.0 | 224 | - | High-accuracy classification with a still-modest compute budget; a strong CNN baseline | [ONNX](https://huggingface.co/onnx-community/mobilenetv4_conv_small.e2400_r224_in1k/resolve/main/onnx/model.onnx) |
| `mobilenetv2_food101` | MobileNetV2 (2021) | Apache-2.0 | 224 | 9.4 | Dish / food categorization in the customer's image (pizza vs sashimi vs pho vs paella vs ...) | [ONNX](https://huggingface.co/AlexKoff88/mobilenet_v2_food101/resolve/main/mobilenet_v2_food101.onnx?download=true) |
| `mobilenetv2_imagenet` | MobileNet (2018) | Apache-2.0 | 224 | 13.3 | Whole-image classification (scene / object category) on a CPU | [ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/image_classification_mobilenet/image_classification_mobilenetv2_2022apr.onnx) |
| `mobilenetv3_small_imagenet` | MobileNet (2019) | BSD-3-Clause | 224 | 9.7 | Ultra-low-latency classification on weak CPUs / microcontroller-class hardware | [ONNX](https://huggingface.co/onnx-community/mobilenetv3_small_100.lamb_in1k/resolve/main/onnx/model.onnx) |
| `places365_resnet50_csail` | ResNet (2017) | CC-BY-4.0 | 224 | 92.5 | Indoor scene / room-type classification (kitchen, bedroom, office, etc.) | [ONNX](https://github.com/OPTIVIZDATA/optiviz-model-weights/releases/download/v2.0.0-models/places365_resnet50_csail.onnx) |
| `ppresnet50_imagenet` | ResNet (2022) | Apache-2.0 | 224 | 97.8 | A higher-accuracy whole-image classifier than mobilenetv2_imagenet when CPU latency allows | [ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/image_classification_ppresnet/image_classification_ppresnet50_2022jan.onnx) |
| `swin_tiny_imagenet` | Swin (2021) | MIT | 224 | - | A transformer-architecture classification baseline at 224px; Transformer -- slightly heavier than a same-accuracy CNN on CPU | [ONNX](https://huggingface.co/Xenova/swin-tiny-patch4-window7-224/resolve/main/onnx/model.onnx) |

## depth_estimation

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `depth_anything_v2_small` | Depth-Anything (2024) | Apache-2.0 | 518 | 94.5 | Monocular depth maps -- 3-D-ish scene understanding, background blur/bokeh, obstacle proximity, novel-view tricks; 518px input; downscale... | [ONNX](https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx) |
| `midas_small` | MiDaS (2021) | MIT | 256 | 63.7 | Lightweight relative-depth on CPU/edge when Depth-Anything-V2 is too heavy; DirectML-incompatible: DirectML EP depth values diverge from ... | [ONNX](https://github.com/isl-org/MiDaS/releases/download/v2_1/model-small.onnx) |

## face_attribute

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `fairface_resnet34_7race` | FairFace (2021) | BSD-3-Clause | 224 | 81.2 | Demographic-aware face analytics (cohort breakdown for retail, broadcast, etc.) | [ONNX](https://github.com/yakhyo/fairface-onnx/releases/download/weights/fairface.onnx) |

## face_detection

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `license_plate_detection_yunet` | YuNet (2023) | MIT | 320 | 4.0 | ANPR / license-plate localisation; tollgate, parking, traffic analytics | [ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/license_plate_detection_yunet/license_plate_detection_lpd_yunet_2023mar.onnx) |
| `yunet_face_detection` | YuNet (2023) | MIT | 640 | 0.2 | Tiny, fast face detection with 5-point landmarks -- the light, license-clean default for detect.face_detect_onnx | [ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx) |

## face_recognition

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `sface_face_recognition` | SFace (2021) | Apache-2.0 | 112 | 36.9 | Face recognition / verification / clustering -- the permissive default (vs the research-licensed InsightFace ArcFace models) | [ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/face_recognition_sface/face_recognition_sface_2021dec.onnx) |

## head_pose_estimation

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `sixdrepnet_resnet50` | 6DRepNet (2022) | MIT | 224 | 150.0 | Driver-monitoring / attention systems (eyes-off-road = yaw beyond +/-20deg) | [ONNX](https://github.com/OPTIVIZDATA/optiviz-model-weights/releases/download/v2.0.0-models/sixdrepnet_resnet50.onnx) |

## image_captioning

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `florence2_base_ft` | Florence-2 (2024) | MIT | 768 | 370.1 | Natural-language image captioning (alt-text, indexing) | [ONNX](https://huggingface.co/onnx-community/Florence-2-base/resolve/main/onnx/decoder_model.onnx) |

## image_restoration

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `nafnet_deblur_gopro` | NAFNet (2025) | MIT | 512 | 87.5 | Motion-deblurring frames before detection/OCR; restoring shaky-cam footage; ~91 MB ONNX (largest in the registry); slow on CPU but OpenCV... | [ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/deblurring_nafnet/deblurring_nafnet_2025may.onnx) |

## image_text_embedding

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `clip_vit_b32_dual` | CLIP (2021) | MIT | 224 | 335.4 | Image embeddings for visual similarity / retrieval / dedup (caller-side NN search) | [ONNX](https://huggingface.co/Xenova/clip-vit-base-patch32/resolve/main/onnx/vision_model.onnx) |
| `siglip2_base_patch16_224_dual` | SigLIP (2025) | Apache-2.0 | 224 | 354.6 | Stronger image embeddings than CLIP-B/32 for visual similarity / retrieval / dedup (multilingual-trained, 2025 SOTA dual encoder) | [ONNX](https://huggingface.co/onnx-community/siglip2-base-patch16-224-ONNX/resolve/main/onnx/vision_model.onnx) |

## instance_segmentation

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `maskrcnn_resnet50_coco` | Mask R-CNN (2017) | BSD-3-Clause | 800 | 169.7 | Per-instance masks with the highest accuracy -- the canonical two-stage instance segmenter | [ONNX](https://media.githubusercontent.com/media/onnx/models/main/validated/vision/object_detection_segmentation/mask-rcnn/model/MaskRCNN-12.onnx) |

## low_light_enhancement

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `retinexformer_lol` | Retinexformer (2023) | MIT | 0 | 6.5 | Learned low-light enhancement (better than the classical preprocess.bimef_enhance / clahe on hard night scenes) | [ONNX](https://github.com/Kazuhito00/Retinexformer-ONNX-Sample/raw/main/onnx_models/retinexformer_lol_v1.onnx) |

## object_detection

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `detr_resnet50_coco` | DETR (2020) | Apache-2.0 | 800 | 159.1 | Transformer-based set-prediction detection (no anchor NMS needed) | [ONNX](https://huggingface.co/Xenova/detr-resnet-50/resolve/main/onnx/model.onnx) |
| `dfine_m_coco` | D-FINE (2024) | Apache-2.0 | 640 | - | A balanced 2024 detector -- better accuracy than dfine_s_coco at moderate cost; DirectML-incompatible: DirectML EP disagrees with CPU (ar... | [ONNX](https://huggingface.co/onnx-community/dfine_m_coco-ONNX/resolve/main/onnx/model.onnx) |
| `dfine_m_obj365` | D-FINE (2024) | Apache-2.0 | 640 | 75.5 | Detecting a wide variety of object types - a wide, broad, open or diverse range of object categories (~365 Objects365 classes vs the 80 i... | [ONNX](https://huggingface.co/onnx-community/dfine_m_obj365-ONNX/resolve/main/onnx/model.onnx) |
| `dfine_s_coco` | D-FINE (2024) | Apache-2.0 | 640 | 39.6 | 2024 SOTA-class small detector -- D-FINE-S beats most YOLO-S at similar latency, Apache-licensed; DirectML-incompatible: DirectML EP disa... | [ONNX](https://huggingface.co/onnx-community/dfine_s_coco-ONNX/resolve/main/onnx/model.onnx) |
| `doclayout_yolo` | DocLayout-YOLO (2024) | Apache-2.0 | 1024 | 71.8 | Document layout analysis -- extract text blocks / titles / tables / figures from page images | [ONNX](https://huggingface.co/wybxc/DocLayout-YOLO-DocStructBench-onnx/resolve/main/doclayout_yolo_docstructbench_imgsz1024.onnx) |
| `faster_rcnn_resnet50_coco` | Faster R-CNN (2017) | BSD-3-Clause | 800 | 168.5 | Accuracy over speed -- two-stage detection with a high-quality RPN | [ONNX](https://media.githubusercontent.com/media/onnx/models/main/validated/vision/object_detection_segmentation/faster-rcnn/model/FasterRCNN-12.onnx) |
| `mediapipe_palm_detect` | MediaPipe (2023) | Apache-2.0 | 192 | 3.7 | Upstream palm/hand detection feeding the existing mediapipe_hand_21kpt keypoint model | [ONNX](https://huggingface.co/opencv/palm_detection_mediapipe/resolve/main/palm_detection_mediapipe_2023feb.onnx) |
| `nanodet_plus_m_coco` | NanoDet (2021) | Apache-2.0 | 320 | - | Edge / embedded CPU deployment (Pi, Jetson Nano) | [ONNX](https://github.com/RangiLyu/nanodet/releases/download/v1.0.0-alpha-1/nanodet-plus-m_320.onnx) |
| `person_detection_mediapipe` | MediaPipe (2023) | Apache-2.0 | 224 | - | Lightweight person detection for single/few-person scenes (fitness, AR, presence) | [ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/person_detection_mediapipe/person_detection_mediapipe_2023mar.onnx) |
| `rtdetr_r101_coco` | RT-DETR (2023) | Apache-2.0 | 640 | - | Highest-accuracy real-time detection when a GPU is available; Large (~280 MB) -- GPU-class only; ~1 s/frame on CPU | [ONNX](https://huggingface.co/onnx-community/rtdetr_r101vd/resolve/main/onnx/model.onnx) |
| `rtdetr_r18_coco` | RT-DETR (2023) | Apache-2.0 | 640 | 78.7 | General-purpose object detection on 80 COCO classes | [ONNX](https://huggingface.co/onnx-community/rtdetr_r18vd/resolve/main/onnx/model.onnx) |
| `rtdetr_r50_coco` | RT-DETR (2023) | Apache-2.0 | 640 | 167.3 | Higher-accuracy object detection when you have a GPU | [ONNX](https://huggingface.co/onnx-community/rtdetr_r50vd/resolve/main/onnx/model.onnx) |
| `rtdetrv2_s_coco` | RT-DETR (2024) | Apache-2.0 | 640 | - | A 2024 RT-DETR refresh -- strong small-object recall, anchor-free, no NMS | [ONNX](https://huggingface.co/onnx-community/rtdetr_v2_r18vd-ONNX/resolve/main/onnx/model.onnx) |
| `rtmdet_s_coco` | RTMDet (2022) | Apache-2.0 | 640 | 38.5 | A balanced Apache-licensed detector when rtmdet_tiny_coco's accuracy isn't enough | [ONNX](https://huggingface.co/bukuroo/RTMDet-ONNX/resolve/main/rtmdet-s-coco.onnx) |
| `rtmdet_tiny_coco` | RTMDet (2022) | Apache-2.0 | 640 | 21.3 | Fast Apache-licensed detector -- RTMDet-tiny is a strong YOLO-S competitor from the OpenMMLab ecosystem | [ONNX](https://huggingface.co/bukuroo/RTMDet-ONNX/resolve/main/rtmdet-tiny-coco.onnx) |
| `yolox_s_coco` | YOLOX (2021) | Apache-2.0 | 640 | 34.2 | Anchor-free object detection with a strong speed/accuracy tradeoff | [ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/object_detection_yolox/object_detection_yolox_2022nov.onnx) |
| `yolox_tiny_coco` | YOLOX (2021) | Apache-2.0 | 416 | - | Tiny Apache-2.0 detector for CPU/edge -- the smaller sibling of the verified yolox_s_coco | [ONNX](https://github.com/Megvii-BaseDetection/YOLOX/releases/download/0.1.1rc0/yolox_tiny.onnx) |

## open_vocab_detection

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `grounding_dino_tiny` | Grounding-DINO (2023) | Apache-2.0 | 800 | 194.4 | Strong zero-shot detection (better COCO-zeroshot AP than OWLv2); phrase-grounding ('the man in the red shirt'); Large + slow on CPU; GPU ... | [ONNX](https://huggingface.co/onnx-community/grounding-dino-tiny-ONNX/resolve/main/onnx/model_quantized.onnx) |
| `owlv2_base_patch16` | OWL-ViT (2023) | Apache-2.0 | 960 | 585.9 | Detecting arbitrary object categories by text prompt without retraining -- 'find the red backpack', long-tail / novel classes, zero-shot;... | [ONNX](https://huggingface.co/Xenova/owlv2-base-patch16-ensemble/resolve/main/onnx/model.onnx) |

## pose_estimation

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `mediapipe_hand_21kpt` | MediaPipe (2023) | Apache-2.0 | 224 | 3.9 | Single-hand keypoints via detect.keypoint_detect_onnx decode=mediapipe (sign-language demos, gesture recognition, AR/VR); Tiny (~4 MB) --... | [ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/handpose_estimation_mediapipe/handpose_estimation_mediapipe_2023feb.onnx) |
| `mediapipe_pose_33kpt` | MediaPipe (2023) | Apache-2.0 | 256 | 5.3 | Single-person body keypoints via detect.keypoint_detect_onnx decode=mediapipe | [ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/pose_estimation_mediapipe/pose_estimation_mediapipe_2023mar.onnx) |
| `rtmo_s_body_17kpt` | RTMO (2023) | Apache-2.0 | 640 | 37.8 | Multi-person sports / dance / fitness / crowd-pose scenes where a separate person detector misses overlapping people | [ONNX](https://download.openmmlab.com/mmpose/v1/projects/rtmo/onnx_sdk/rtmo-s_8xb32-600e_body7-640x640-dac2bf74_20231211.zip) |
| `rtmpose_hand_21kpt` | RTMPose (2023) | Apache-2.0 | 256 | 52.5 | Hand keypoints / gesture recognition downstream of a hand detector | [ONNX](https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/onnx_sdk/rtmpose-m_simcc-hand5_pt-aic-coco_210e-256x256-74fb594_20230320.zip) |
| `rtmpose_l_body_17kpt` | RTMPose (2023) | Apache-2.0 | 192 | 105.5 | Flagship body-pose accuracy when rtmpose_m_body_17kpt's AP isn't enough (e.g. clinical / sports-analytics demos) | [ONNX](https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/onnx_sdk/rtmpose-l_simcc-body7_pt-body7_420e-256x192-4dba18fc_20230504.zip) |
| `rtmpose_m_body_17kpt` | RTMPose (2023) | Apache-2.0 | 192 | 51.8 | Higher-accuracy person keypoints when rtmpose_s_body_17kpt's AP isn't enough | [ONNX](https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/onnx_sdk/rtmpose-m_simcc-body7_pt-body7_420e-256x192-e48f03d0_20230504.zip) |
| `rtmpose_s_body_17kpt` | RTMPose (2023) | Apache-2.0 | 192 | 20.9 | Person body keypoints downstream of a person detector (sport, ergonomics, safety-vest demos) | [ONNX](https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/onnx_sdk/rtmpose-s_simcc-body7_pt-body7_420e-256x192-acd4a1ef_20230504.zip) |
| `rtmpose_t_body_17kpt` | RTMPose (2023) | Apache-2.0 | 192 | 12.7 | Person-keypoint estimation downstream of a person detector | [ONNX](https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/onnx_sdk/rtmpose-t_simcc-body7_pt-body7_420e-256x192-026a1439_20230504.zip) |
| `rtmw_l_wholebody_133kpt` | RTMPose (2023) | Apache-2.0 | 192 | 218.1 | Whole-body keypoints -- body + feet + face + both hands in one pass (sign language, AR avatars, gait+gesture) | [ONNX](https://download.openmmlab.com/mmpose/v1/projects/rtmw/onnx_sdk/rtmw-dw-x-l_simcc-cocktail14_270e-256x192_20231122.zip) |

## promptable_segmentation

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `efficientsam_ti` | SAM (2023) | Apache-2.0 | 1024 | 39.4 | Promptable cutout (click a point / draw a box -> mask); detect-then-segment using bboxes as prompts | [ONNX](https://github.com/labelmeai/efficient-sam/releases/download/onnx-models-20231225/efficient_sam_vitt.onnx) |
| `mobilesam_decoder` | SAM (2023) | Apache-2.0 | 1024 | 15.8 | Promptable segmentation (point or box prompt -> mask) | [ONNX](https://huggingface.co/Xenova/slimsam-77-uniform/resolve/main/onnx/prompt_encoder_mask_decoder.onnx) |
| `sam2_1_hiera_tiny` | SAM (2024) | Apache-2.0 | 1024 | 20.2 | Latest-generation (2024) promptable segmentation under Apache-2.0 -- better mask quality than SAM-1 ViT-B at a third of the encoder size | [ONNX](https://github.com/OPTIVIZDATA/optiviz-model-weights/releases/download/v2.0.0-models/sam2_1_hiera_tiny.onnx) |
| `sam_vit_b` | SAM (2023) | Apache-2.0 | 1024 | 15.8 | Battle-tested promptable segmentation under a permissive licence (the original SAM ViT-B) | [ONNX](https://huggingface.co/Xenova/sam-vit-base/resolve/main/onnx/prompt_encoder_mask_decoder.onnx) |

## reid

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `youtu_reid_baseline` | ReID (2021) | Apache-2.0 | 128 | 101.9 | Robust multi-person tracking -- re-identify people across occlusions / camera gaps; ReID-augmented tracking (ByteTrack/StrongSORT-style) | [ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/person_reid_youtureid/person_reid_youtu_2021nov.onnx) |

## semantic_segmentation

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `pphumanseg_human_seg` | PP-HumanSeg (2022) | Apache-2.0 | 192 | 5.9 | Person/background segmentation -- virtual backgrounds, person-cutout, presence masks | [ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/human_segmentation_pphumanseg/human_segmentation_pphumanseg_2023mar.onnx) |
| `ppliteseg_cityscapes` | PP-LiteSeg (2022) | Apache-2.0 | 1024 | - | Lightweight real-time street-scene segmentation (Apache-2.0 alternative to pidnet_s_cityscapes) | [ONNX](https://huggingface.co/Xenova/segformer-b0-finetuned-cityscapes-1024-1024/resolve/main/onnx/model.onnx) |

## super_resolution

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `swinir_classical_sr_x4` | Swin2SR (2021) | Apache-2.0 | 128 | - | High-quality x4 super-resolution when latency isn't critical; also has SwinIR denoise/JPEG-artefact variants; Transformer-based -- slower... | [ONNX](https://huggingface.co/Xenova/swin2SR-classical-sr-x4-64/resolve/main/onnx/model.onnx) |

## text_detection

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `db_text_detection_ic15` | DBNet (2020) | Apache-2.0 | 736 | - | Locating text regions in natural images / documents / signage / receipts (pre-OCR step) | [ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/text_detection_ppocr/text_detection_cn_ppocrv3_2023may.onnx) |
| `ppocrv5_server_det` | PP-OCRv5 (2025) | Apache-2.0 | 960 | 84.0 | Document text detection (printed forms, scanned PDFs, page layout pre-OCR) | [ONNX](https://huggingface.co/monkt/paddleocr-onnx/resolve/main/detection/v5/det.onnx) |

## text_recognition

| Model ID | Family (Year) | License | Input | Size (MB) | Notes & Hardware Caveats | Weights |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `crnn_en_opencv_zoo` | CRNN (2021) | Apache-2.0 | 0 | 32.3 | End-to-end OCR fallback when PaddleOCR-en's charset/encoding doesn't match a customer's text (e.g. all-lowercase domain like book scans) | [ONNX](https://github.com/opencv/opencv_zoo/raw/main/models/text_recognition_crnn/text_recognition_CRNN_EN_2021sep.onnx) |
| `paddleocr_en_v4_rec_mobile` | PaddleOCR (2024) | Apache-2.0 | 0 | 7.3 | End-to-end OCR after detect.text_detect_onnx (paired with db_text_detection_ic15 or similar) | [ONNX](https://www.modelscope.cn/models/RapidAI/RapidOCR/resolve/v3.8.0/onnx/PP-OCRv4/rec/en_PP-OCRv4_rec_mobile.onnx) |
| `trocr_base_handwritten` | TrOCR (2021) | MIT | 384 | 238.0 | Handwritten text recognition (IAM Handwriting, cursive English forms) | [ONNX](https://huggingface.co/Xenova/trocr-base-handwritten/resolve/main/onnx/decoder_model_merged_quantized.onnx) |

---

Need help selecting, combining, and deploying ONNX models on CPU or CUDA hardware?
- Try the online agent: https://cv.optivizdata.com/app
- Explore OptivizVision: https://optivizdata.com/cv-solution
- Read our industrial weld inspection case study: https://optivizdata.com/case-studies/weld-inspection
