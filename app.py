import qrcode


portfolio_url = "https://zubenathi-samkile.github.io/PORTFOLIO/"
qr = qrcode.make(portfolio_url)
qr.save("portfolio_qr.png")

print(" QR Code saved as portfolio_qr.png")
