# barcode_gen

Small Python utility to generate linear barcodes (Code128, EAN13, UPC) and QR codes.

Quickstart

1. Create a virtualenv and install dependencies:

```powershell
python -m venv .venv; .\.venv\Scripts\activate; pip install -r requirements.txt
```

2. Generate a barcode:

```powershell
python generate_barcode.py "123456789012" -t ean13 -o my_ean13.png
python generate_barcode.py "hello" -t qrcode -o hello_qr.png

# PDF417 (2D stacked barcode)
python generate_barcode.py "PDF417 data" -t pdf417 -o pdf417.png
```

Files

- `generate_barcode.py` - main script and function
- `requirements.txt` - dependencies
- `tests/` - pytest tests
