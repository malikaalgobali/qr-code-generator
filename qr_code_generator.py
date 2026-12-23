import qrcode

text = input("Enter a link or text: ")
img = qrcode.make(text)
img.save("qr_code.png")
print("QR Code created successfully!")
