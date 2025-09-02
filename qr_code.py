import qrcode

# website_link = 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'

# version parameter is an integer from 1 to 40 that controls the size of the QR code
# box_size parameter controls how many pixels each “box” of the QR code is
# border parameter controls how many boxes thick the border should be

print('Hello! Welcome to create your own QR Code! Please follow the instructions to make your own QR Code.')

website_link = input('Where should the QR Code go to (insert link): ')
file_name = input('Name the .png file for the QR Code: ')

ver = int(input('Enter a number 1-40 to set the size of the QR Code: '))
size = int(input('Enter a number for the number of pixels per box: '))
bord = int(input('Enter a number for how big you want the border to be (white space around the QR): '))

qr = qrcode.QRCode(version = ver, box_size = size, border = bord)

# link is added to QR Code and the QR is made
qr.add_data(website_link)
qr.make()

# saves the QR Code as an image pillow object
img = qr.make_image(fill_color = 'black', back_color = 'white')

# store and save the file (specify file name in brackets)
img.save(f'{file_name}.png')
