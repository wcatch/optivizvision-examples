# OptivizVision Examples & Permissive-License ONNX CV Catalog

Curated **permissive-license ONNX computer vision model reference** (Apache-2.0, MIT, and BSD-3-Clause declared upstream), runnable multi-stage Python CV examples, and MCP pipeline templates from **[OPTIVIZDATA Inc.](https://optivizdata.com)**.

- **Try OptivizVision Online (No Setup):** https://cv.optivizdata.com/app
- **Product Overview & Deployment:** https://optivizdata.com/cv-solution
- **Industrial Case Study (10,388-Part Local CPU Weld Inspection):** https://optivizdata.com/case-studies/weld-inspection

> **Important License & Legal Disclaimer:** This repository's scripts, templates, and catalog metadata are licensed under Apache-2.0. **OPTIVIZDATA Inc. does not host or redistribute third-party model weights.** The licenses listed in `catalog/` reflect the upstream license declared by each publisher at the time of cataloging and are provided **for informational reference only -- not legal advice and not a warranty of commercial suitability**. Before commercial or production use, you must independently verify upstream repository licenses, model weight licenses, and underlying training-dataset terms (such as COCO or ImageNet terms) with qualified legal counsel.

---

## Why This Repository Exists

Teams building computer vision systems hit three recurring engineering roadblocks:

1. **Upstream license visibility:** Many popular CV repositories carry copyleft (AGPL/GPL) or non-commercial weight terms that teams only notice late in evaluation. Starting from permissive-license upstream models reduces avoidable rework.
2. **Hardware execution surprises:** An ONNX model that looks strong in benchmarks can silently diverge on DirectML or miss latency budgets on CPU-only industrial PCs.
3. **Single-model tunnel vision:** Real production accuracy usually requires chaining preprocessing (CLAHE, dehazing, alignment), classical geometry, and neural inference -- then measuring latency on your actual samples.

---

## Curated Permissive-License ONNX Model Catalog

We maintain an audited public reference of **35 ONNX models across 10 task families** whose upstream publishers declare **Apache-2.0, MIT, or BSD-3-Clause** licenses:

- Full Markdown reference with direct upstream download links and CPU/CUDA/DirectML notes: [`catalog/PERMISSIVE_ONNX_CATALOG.md`](./catalog/PERMISSIVE_ONNX_CATALOG.md)
- Machine-readable JSON catalog (including SHA-256 hashes, declared upstream licenses, and limitations): [`catalog/catalog.json`](./catalog/catalog.json)

### Overview by Task Family

| Task Family | Models | Example Upstream Families |
| :--- | ---: | :--- |
| Object Detection | 13 | D-FINE, RT-DETR / RT-DETRv2, YOLOX, NanoDet-Plus, DETR, Faster R-CNN, MediaPipe |
| Classification & Vision-Language | 7 | MobileNetV2/V3, PP-ResNet50, Swin-Tiny, CLIP, SigLIP 2, Florence-2 |
| Segmentation (Promptable, Instance, Semantic) | 4 | SAM ViT-B, EfficientSAM-Ti, Mask R-CNN, PP-HumanSeg |
| OCR (Text Detection & Recognition) | 3 | PP-OCRv3 Det (OpenCV Zoo), CRNN-EN, PP-OCRv4 Mobile Rec |
| Open-Vocabulary Detection | 2 | Grounding DINO Tiny, OWLv2 |
| Pose Estimation | 2 | MediaPipe Pose (33-kpt), MediaPipe Hand (21-kpt) |
| Face & License Plate Detection | 2 | YuNet (OpenCV Zoo) |
| Depth Estimation | 2 | Depth Anything V2 Small (Small variant only; Base/Large are CC-BY-NC-4.0), MiDaS Small |

---

## Runnable Standalone Examples

All examples run locally on standard CPU hardware with zero proprietary dependencies and include an offline `--selftest` mode.

### 1. Permissive ONNX Object Detection (`examples/01_permissive_onnx_detect`)

Letterbox preprocessing + ONNX Runtime CPU/CUDA inference template for Apache-2.0 D-FINE / RT-DETR models.

```bash
pip install -r examples/01_permissive_onnx_detect/requirements.txt
python examples/01_permissive_onnx_detect/run_detect.py --selftest
```

### 2. Multi-Stage CV Pipeline (`examples/02_multistage_cv_pipeline`)

Demonstrates chaining CLAHE contrast normalization, denoising, Otsu segmentation, contour measurement, and per-stage millisecond timing on low-contrast uneven-lighting frames.

```bash
python examples/02_multistage_cv_pipeline/run_pipeline.py --selftest
```

### 3. OK-Only Anomaly Inspection Concept (`examples/03_ok_only_anomaly_concept`)

Educational demonstration using **100% synthetic images** showing how to fit a reference median and quantile threshold strictly from normal (`OK`) samples and render localized anomaly heatmaps on CPU -- the core paradigm behind our [industrial weld inspection deployment](https://optivizdata.com/case-studies/weld-inspection).

```bash
python examples/03_ok_only_anomaly_concept/demo_ok_only.py --selftest
```

### 4. MCP Agent Pipeline Configs (`examples/04_mcp_pipeline_configs`)

Illustrative JSON workflows showing how OptivizVision's Model Context Protocol (MCP) agent composes preprocessing, ONNX inference, postprocessing, and rendering steps. See [`examples/04_mcp_pipeline_configs/README.md`](./examples/04_mcp_pipeline_configs/README.md).

---

## From Prototype to Production with OptivizVision

Want to test multiple vision workflows on your own images before writing integration code?

1. **Try the online agent:** Describe your task in plain language and upload sample images at [cv.optivizdata.com/app](https://cv.optivizdata.com/app).
2. **Review real evidence:** Compare annotated outputs, execution device, and measured processing time across candidate pipelines.
3. **Deploy on your infrastructure:** OPTIVIZDATA builds and deploys custom local CPU/GPU computer vision systems and on-premise C++/ONNX bundles. Learn more at [optivizdata.com/cv-solution](https://optivizdata.com/cv-solution) or contact us at [optivizdata.com/contact](https://optivizdata.com/contact?interest=computer-vision).

---

## License & Attribution

- **This repository** (scripts, templates, and catalog metadata) is licensed under the **Apache License 2.0**. See [`LICENSE`](./LICENSE).
- **Third-party ONNX models** linked in `catalog/` are not hosted or redistributed by OPTIVIZDATA Inc. and remain subject to their respective upstream code, weight, and training-dataset licenses. Nothing in this repository constitutes legal advice.
