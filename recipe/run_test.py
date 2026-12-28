import zxingcpp

fmt = zxingcpp.BarcodeFormat.QRCode
text = "conda-forge"

barcode = zxingcpp.create_barcode(text, fmt)
assert barcode.valid
assert barcode.text == text

image = barcode.to_image(scale=3)
result = zxingcpp.read_barcode(image, formats=None)
assert result is not None
assert result.valid
assert result.format == fmt
assert result.text == text
