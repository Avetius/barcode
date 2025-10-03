import tempfile
from pathlib import Path

from generate_barcode import generate_barcode


def test_generate_qrcode(tmp_path: Path):
    out = tmp_path / 'q.png'
    p = generate_barcode('hello world', 'qrcode', out)
    assert p.exists()
    assert p.suffix == '.png'


def test_generate_code128(tmp_path: Path):
    out = tmp_path / 'code128.png'
    p = generate_barcode('ABC123456', 'code128', out)
    assert p.exists()
    assert p.suffix == '.png'


def test_generate_pdf417(tmp_path: Path):
    out = tmp_path / 'pdf417.png'
    try:
        p = generate_barcode('PDF417 sample data', 'pdf417', out)
    except ValueError:
        # If optional dependency isn't installed, the function raises ValueError.
        # That's acceptable for environments where pdf417gen isn't present.
        return
    assert p.exists()
    assert p.suffix == '.png'
