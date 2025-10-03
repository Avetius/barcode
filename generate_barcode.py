#!/usr/bin/env python3
"""Simple barcode generator CLI and library helpers.

Supports linear barcodes (via python-barcode) and QR codes (via qrcode).
"""
from pathlib import Path
import argparse
import sys

import barcode
from barcode.writer import ImageWriter
import qrcode

# optional pdf417 support
# Try importing the library under either of the names it may be installed as.
try:
    import pdf417
except Exception:
    try:
        # Some installations / packaging may expose the module under a different
        # name; attempt to import `pdf417gen` and alias it to `pdf417`.
        import pdf417gen as pdf417
    except Exception:  # gracefully handle missing optional dependency
        pdf417 = None


def generate_barcode(data: str, btype: str, output: Path) -> Path:
    """Generate a barcode image and return the Path to the saved file.

    Args:
        data: The data to encode (string).
        btype: Barcode type. For linear barcodes use names supported by
               python-barcode (e.g. "code128", "ean13", "upc"). For QR
               codes use "qrcode".
        output: Output file path. If no suffix is provided, ".png" is used.

    Raises:
        ValueError: If the barcode type or data is invalid.
    """
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)

    # Ensure we have an extension; python-barcode.ImageWriter writes PNG by default
    if output.suffix == "":
        output = output.with_suffix('.png')

    if btype.lower() == 'qrcode':
        img = qrcode.make(data)
        img.save(output)
        return output

    if btype.lower() in ('pdf417', 'pdf-417'):
        if pdf417 is None:
            raise ValueError('pdf417 support requires the "pdf417gen" package. Install with: pip install pdf417gen')
        # encode the data into PDF417 codes and render to a PIL image
        codes = pdf417.encode(data, columns=6, security_level=2)
        img = pdf417.render_image(codes, scale=3, ratio=3)
        img.save(output)
        return output

    # Linear barcodes via python-barcode
    try:
        writer = ImageWriter()
        # python-barcode's save() expects filename without extension
        base = str(output.with_suffix(''))
        bc = barcode.get(btype, data, writer=writer)
        saved = bc.save(base)
        return Path(saved)
    except Exception as exc:  # pragma: no cover - bubble user-facing errors
        raise ValueError(f'failed to generate barcode: {exc}')


def _build_parser():
    p = argparse.ArgumentParser(description='Generate barcode images (linear and QR).')
    p.add_argument('data', help='Data to encode in the barcode')
    p.add_argument('-t', '--type', default='code128', help='Barcode type: code128, ean13, upc, qrcode (default: code128)')
    p.add_argument('-o', '--output', default='barcode.png', help='Output filename (default: barcode.png)')
    return p


def main(argv=None):
    argv = argv or sys.argv[1:]
    parser = _build_parser()
    args = parser.parse_args(argv)
    out = generate_barcode(args.data, args.type, Path(args.output))
    print(str(out))


if __name__ == '__main__':
    main()
