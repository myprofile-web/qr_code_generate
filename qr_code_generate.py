import qrcode
url = input("Enter The url : = ").strip()
img = qrcode.make(url)
img.save("ReadyWithCode_QR.png")
print("QR_code")