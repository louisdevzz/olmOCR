FROM nvidia/cuda:12.8.1-runtime-ubuntu22.04

ENV DEBIAN_FRONTEND=noninteractive
ENV TZ=Etc/UTC
ENV PYTHONUNBUFFERED=1
ENV HF_HOME=/root/.cache/huggingface
ENV HF_HUB_ENABLE_HF_TRANSFER=1
ENV TRANSFORMERS_VERBOSITY=info

WORKDIR /app

# Cài Python 3.11 + pip
RUN apt-get update && apt-get install -y software-properties-common git poppler-utils curl rustc cargo && \
	apt-get install -y tzdata && \
	add-apt-repository ppa:deadsnakes/ppa -y && \
	apt-get update && apt-get install -y python3.11 python3.11-venv python3.11-distutils && \
	curl -sS https://bootstrap.pypa.io/get-pip.py | python3.11 && \
	rm -rf /var/lib/apt/lists/*

# Upgrade pip
RUN python3.11 -m pip install --upgrade pip setuptools wheel

# Cài dependencies
RUN python3.11 -m pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu128
RUN python3.11 -m pip install --only-binary=:all: "tokenizers>=0.20,<0.22"
RUN python3.11 -m pip install "huggingface_hub[hf_transfer]" "transformers>=4.49,<5" accelerate pillow compressed-tensors
RUN python3.11 -m pip install pypdf
RUN python3.11 -m pip install olmocr

# Copy code
COPY . .

# Run file
CMD ["python3.11", "app.py", "--pdf", "/app/congthuctinh.pdf", "--all-pages", "--output-md", "/app/output.md"]