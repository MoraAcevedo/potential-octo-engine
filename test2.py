import qrcode

textomora = input ('Dime el tecto para el QR Mora')
img = qrcode.make(textomora)

textoimg = input ('Dime el nombre de la imagen para el QR Mora')
img.save(textoimg + '.png')