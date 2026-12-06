"""Standalone permissive-license ONNX object detection example (D-FINE / RT-DETR).

Usage:
  python run_detect.py --selftest
  python run_detect.py --model path/to/dfine_s_coco.onnx --image sample.jpg --out result.jpg
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import cv2
import numpy as np

DEFAULT_INPUT_SIZE = 640


def preprocess_letterbox(image_bgr: np.ndarray, size: int = DEFAULT_INPUT_SIZE) -> tuple[np.ndarray, float, tuple[int, int]]:
    """Resize with aspect ratio preserved and pad to square (size x size) NCHW float32."""
    h, w = image_bgr.shape[:2]
    scale = min(size / float(w), size / float(h))
    nw, nh = int(round(w * scale)), int(round(h * scale))
    resized = cv2.resize(image_bgr, (nw, nh), interpolation=cv2.INTER_LINEAR)
    canvas = np.full((size, size, 3), 114, dtype=np.uint8)
    pad_x = (size - nw) // 2
    pad_y = (size - nh) // 2
    canvas[pad_y : pad_y + nh, pad_x : pad_x + nw] = resized
    rgb = cv2.cvtColor(canvas, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0
    nchw = np.transpose(rgb, (2, 0, 1))[None, ...]
    return np.ascontiguousarray(nchw), scale, (pad_x, pad_y)


def run_selftest() -> dict:
    """Verify preprocessing, tensor shape, and timing offline on a synthetic frame."""
    t0 = time.perf_counter()
    synthetic = np.full((480, 640, 3), 24, dtype=np.uint8)
    cv2.rectangle(synthetic, (80, 110), (260, 360), (210, 180, 70), -1)
    cv2.circle(synthetic, (460, 240), 75, (80, 200, 140), -1)

    tensor, scale, pad = preprocess_letterbox(synthetic, DEFAULT_INPUT_SIZE)
    assert tensor.shape == (1, 3, DEFAULT_INPUT_SIZE, DEFAULT_INPUT_SIZE), f"Unexpected shape {tensor.shape}"
    assert tensor.dtype == np.float32
    assert 0.0 <= float(tensor.min()) and float(tensor.max()) <= 1.0

    ort_available = False
    providers: list[str] = []
    try:
        import onnxruntime as ort  # type: ignore

        ort_available = True
        providers = list(ort.get_available_providers())
    except ImportError:
        pass

    elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
    return {
        "ok": True,
        "mode": "selftest",
        "input_shape": list(tensor.shape),
        "scale": round(scale, 4),
        "pad_xy": list(pad),
        "onnxruntime_available": ort_available,
        "available_providers": providers,
        "elapsed_ms": elapsed_ms,
    }


def run_inference(model_path: Path, image_path: Path, score_thresh: float, out_path: Path | None) -> dict:
    """Run an exported RT-DETR / D-FINE style ONNX model on CPU or CUDA."""
    import onnxruntime as ort  # type: ignore

    image_bgr = cv2.imread(str(image_path))
    if image_bgr is None:
        raise FileNotFoundError(f"Could not read image: {image_path}")

    t0 = time.perf_counter()
    providers = [p for p in ("CUDAExecutionProvider", "CPUExecutionProvider") if p in ort.get_available_providers()]
    if not providers:
        providers = ["CPUExecutionProvider"]

    session = ort.InferenceSession(str(model_path), providers=providers)
    active_provider = session.get_providers()[0]

    t_pre0 = time.perf_counter()
    tensor, _, _ = preprocess_letterbox(image_bgr, DEFAULT_INPUT_SIZE)
    h, w = image_bgr.shape[:2]
    t_pre_ms = round((time.perf_counter() - t_pre0) * 1000.0, 2)

    inputs = {}
    for inp in session.get_inputs():
        name_low = inp.name.lower()
        if "size" in name_low:
            inputs[inp.name] = np.array([[w, h]], dtype=np.int64)
        else:
            inputs[inp.name] = tensor

    t_inf0 = time.perf_counter()
    outputs = session.run(None, inputs)
    t_inf_ms = round((time.perf_counter() - t_inf0) * 1000.0, 2)

    detections = []
    if len(outputs) >= 3:
        labels, boxes, scores = outputs[0][0], outputs[1][0], outputs[2][0]
        for lbl, box, sc in zip(labels, boxes, scores):
            if float(sc) < score_thresh:
                continue
            x1, y1, x2, y2 = [int(round(v)) for v in box]
            detections.append({"class_id": int(lbl), "score": round(float(sc), 4), "box_xyxy": [x1, y1, x2, y2]})
            cv2.rectangle(image_bgr, (x1, y1), (x2, y2), (50, 210, 120), 2)
            cv2.putText(
                image_bgr,
                f"cls:{int(lbl)} {float(sc):.2f}",
                (x1, max(16, y1 - 6)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (50, 210, 120),
                1,
                cv2.LINE_AA,
            )

    if out_path is not None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(out_path), image_bgr)

    return {
        "ok": True,
        "provider": active_provider,
        "preprocess_ms": t_pre_ms,
        "inference_ms": t_inf_ms,
        "total_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "detections": detections,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Permissive-license ONNX object detection example.")
    parser.add_argument("--selftest", action="store_true", help="Run offline preprocessing and environment check.")
    parser.add_argument("--model", type=Path, help="Path to Apache-2.0 ONNX model (e.g. dfine_s_coco.onnx).")
    parser.add_argument("--image", type=Path, help="Path to input image.")
    parser.add_argument("--score-thresh", type=float, default=0.45, help="Minimum confidence threshold.")
    parser.add_argument("--out", type=Path, default=None, help="Optional annotated output image path.")
    args = parser.parse_args()

    if args.selftest:
        print(json.dumps(run_selftest(), indent=2))
        return

    if not args.model or not args.image:
        parser.error("Provide --model and --image, or run with --selftest.")

    print(json.dumps(run_inference(args.model, args.image, args.score_thresh, args.out), indent=2))


if __name__ == "__main__":
    main()
