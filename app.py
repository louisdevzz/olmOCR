import torch
import base64
import argparse
from pathlib import Path

from io import BytesIO
from PIL import Image
from pypdf import PdfReader
from transformers import AutoProcessor, Qwen2_5_VLForConditionalGeneration

from olmocr.data.renderpdf import render_pdf_to_base64png
from olmocr.prompts import build_no_anchoring_v4_yaml_prompt


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Parse PDF with olmOCR model")
    parser.add_argument(
        "--pdf",
        default="/app/congthuctinh.pdf",
        help="Path to PDF file",
    )
    parser.add_argument(
        "--page",
        type=int,
        default=1,
        help="1-based page number to parse",
    )
    parser.add_argument(
        "--all-pages",
        action="store_true",
        help="Parse all pages in the PDF",
    )
    parser.add_argument(
        "--max-new-tokens",
        type=int,
        default=256,
        help="Maximum generated tokens",
    )
    parser.add_argument(
        "--output-md",
        default=None,
        help="Output markdown file path. Default: same name as PDF with .md extension",
    )
    return parser.parse_args()


def load_model_and_processor():
    print("Loading olmOCR model... (first run will download weights)")
    if torch.cuda.is_available():
        print("CUDA detected. Loading model with device_map='auto'.")
        model = Qwen2_5_VLForConditionalGeneration.from_pretrained(
            "allenai/olmOCR-2-7B-1025-FP8",
            dtype="auto",
            device_map="auto",
        ).eval()
    else:
        print("CUDA not detected. Loading model on CPU.")
        model = Qwen2_5_VLForConditionalGeneration.from_pretrained(
            "allenai/olmOCR-2-7B-1025-FP8",
            dtype="auto",
        ).eval()

    print("Loading processor...")
    processor = AutoProcessor.from_pretrained("Qwen/Qwen2.5-VL-7B-Instruct")
    print("Model and processor are ready.")
    return model, processor


def run_ocr_for_page(model, processor, pdf_path: Path, page: int, max_new_tokens: int) -> str:
    image_base64 = render_pdf_to_base64png(
        str(pdf_path),
        page,
        target_longest_image_dim=1288,
    )

    messages = [
        {
            "role": "user",
            "content": [
                {"type": "text", "text": build_no_anchoring_v4_yaml_prompt()},
                {
                    "type": "image_url",
                    "image_url": {"url": f"data:image/png;base64,{image_base64}"},
                },
            ],
        }
    ]

    text = processor.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    main_image = Image.open(BytesIO(base64.b64decode(image_base64)))

    inputs = processor(
        text=[text],
        images=[main_image],
        padding=True,
        return_tensors="pt",
    )

    target_device = model.device
    inputs = {key: value.to(target_device) for (key, value) in inputs.items()}

    output = model.generate(
        **inputs,
        temperature=0.1,
        max_new_tokens=max_new_tokens,
        num_return_sequences=1,
        do_sample=True,
    )

    prompt_length = inputs["input_ids"].shape[1]
    new_tokens = output[:, prompt_length:]
    text_output = processor.tokenizer.batch_decode(new_tokens, skip_special_tokens=True)
    return text_output[0]


def main() -> None:
    args = parse_args()
    pdf_path = Path(args.pdf)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    output_md_path = Path(args.output_md) if args.output_md else pdf_path.with_suffix(".md")

    model, processor = load_model_and_processor()

    if args.all_pages:
        total_pages = len(PdfReader(str(pdf_path)).pages)
        pages = range(1, total_pages + 1)
    else:
        pages = [args.page]

    markdown_sections = [f"# OCR Result: {pdf_path.name}"]

    for page in pages:
        print(f"=== Page {page} ===")
        page_result = run_ocr_for_page(
            model=model,
            processor=processor,
            pdf_path=pdf_path,
            page=page,
            max_new_tokens=args.max_new_tokens,
        )
        print(page_result)
        markdown_sections.append(f"\n## Page {page}\n")
        markdown_sections.append(page_result.strip())

    output_md_path.write_text("\n\n".join(markdown_sections), encoding="utf-8")
    print(f"\nSaved markdown: {output_md_path}")


if __name__ == "__main__":
    main()
