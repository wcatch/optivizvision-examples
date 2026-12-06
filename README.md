# OptivizVision Examples & Commercial-Safe ONNX CV Catalog

Curated, **license-clean commercial ONNX computer vision models** (zero GPL/AGPL weights), runnable multi-stage Python CV examples, and MCP pipeline templates from **[OPTIVIZDATA Inc.](https://optivizdata.com)**.

- **Try OptivizVision Online (No Setup):** https://cv.optivizdata.com/app
- **Product Overview & Deployment:** https://optivizdata.com/cv-solution
- **Industrial Case Study (10,388-Part Local CPU Weld Inspection):** https://optivizdata.com/case-studies/weld-inspection

---

## Why This Repository Exists

Teams shipping commercial computer vision systems hit three recurring roadblocks:

1. **Licensing traps:** Many popular CV repositories ship under AGPL/GPL or non-commercial model weights, creating legal friction for closed-source on-premise products.
2. **Hardware execution surprises:** An ONNX model that looks fine in a paper can fail silently on DirectML or run too slowly on edge CPUs.
3. **Single-model tunnel vision:** Real production accuracy usually requires chaining preprocessing (CLAHE, dehazing, alignment), classical geometry, and neural inference -- then measuring latency on your actual samples.

This repository shares our public, Apache-2.0 reference catalog and standalone educational scripts so CV engineers can start from verified, commercial-safe building blocks.

---

## License-Clean Commercial ONNX Model Catalog

We maintain a verified catalog of **62 permissive-license ONNX models across 21 task families** (Apache-2.0, MIT, BSD, MPL-2.0 only -- **no GPL, AGPL, or CC-BY-NC weights**):

- Full Markdown catalog with direct download links and CPU/CUDA/DirectML notes: [`catalog/COMMERCIAL_ONNX_CATALOG.md`](./catalog/COMMERCIAL_ONNX_CATALOG.md)
- Machine-readable JSON catalog (including SHA-256 hashes and limitations): [`catalog/catalog.json`](./catalog/catalog.json)

### Highlights by Task Family

| Task Family | Verified Permissive Models | Example Families |
| :--- | ---: | :--- |
| Object Detection | 17 | D-FINE (Apache-2.0), RT-DETR, YOLOX, NanoDet-Plus |
| Pose Estimation | 9 | RTMPose, ViTPose-ONNX |
| Image Classification | 7 | ConvNeXt, MobileNetV3, Swin, EVA |
| Semantic & Promptable Segmentation | 8 | SegFormer, DeepLabV3, SAM-family ONNX |
| OCR (Text Detection & Recognition) | 5 | PP-OCRv4, DBNet, CRNN / SVTR |
| Open-Vocab, Depth, Enhancement, Tracking & More | 16 | Depth Anything / MiDaS, ReID, Super-Resolution, Low-Light |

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

## License

This repository (scripts, templates, and catalog metadata) is licensed under the **Apache License 2.0**. See [`LICENSE`](./LICENSE). Individual third-party ONNX model weights linked in `catalog/` remain subject to their respective upstream permissive licenses (listed per model in `catalog/catalog.json`).
