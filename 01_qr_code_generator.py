# QR Code Generator
# Install: pip install qrcode[pil]

import qrcode

text = input("Enter text or URL: ")
image = qrcode.make(text)
image.save("my_qr.png")

print("QR code saved as my_qr.png")
