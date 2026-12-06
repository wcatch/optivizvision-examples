# OptivizVision MCP Pipeline Templates

These JSON templates illustrate how an AI agent orchestrates multi-stage computer vision workflows through the **Model Context Protocol (MCP)** in [OptivizVision](https://optivizdata.com/cv-solution).

## Standard MCP Agent Workflow

Rather than forcing every visual task through a single fixed detector, the OptivizVision agent follows four deterministic steps:

1. **`analyze_image`**: Probes resolution, channels, brightness, and sharpness on sample inputs.
2. **`recommend_pipeline` / `recommend_model`**: Selects candidate classical + ONNX methods from the license-clean catalog, filtering for commercial-use safety and hardware compatibility (CPU vs. CUDA).
3. **`validate_config`**: Pre-flights step schemas, parameter bounds, and model compatibility before execution.
4. **`run_pipeline`**: Executes the composed pipeline on user samples and returns annotated outputs, structured JSON results, execution device, and measured processing time.

## Included Templates

- [`object_counting.json`](./object_counting.json) -- Permissive Apache-2.0 ONNX detection + NMS + per-class counting + rendering.
- [`ocr_and_enhance.json`](./ocr_and_enhance.json) -- CLAHE + unsharp mask preprocessing chained into text detection and OCR.
- [`pose_estimation.json`](./pose_estimation.json) -- Human pose keypoint estimation and skeleton rendering.

## Try It Online (No Setup Required)

Upload your own sample images and describe your visual objective in plain language at:

- **Online Trial:** https://cv.optivizdata.com/app
- **Product Overview:** https://optivizdata.com/cv-solution
- **Industrial Deployment Case Study:** https://optivizdata.com/case-studies/weld-inspection
