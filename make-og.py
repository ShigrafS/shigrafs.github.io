from PIL import Image, ImageFilter, ImageDraw

W, H = 1200, 630
src = Image.open('SS.jpeg').convert('RGB')

# Blurred, dimmed background built from the same photo.
bg = src.resize((W, W), Image.LANCZOS)
top = (W - H) // 2
bg = bg.crop((0, top, W, top + H)).filter(ImageFilter.GaussianBlur(30))
dark = Image.new('RGB', (W, H), (26, 26, 26))
bg = Image.blend(bg, dark, 0.45)

# Rounded card in the middle with the sharp photo.
size = 340
pad = 10
photo = src.resize((size, size), Image.LANCZOS)
card = Image.new('RGB', (size + pad * 2, size + pad * 2), (252, 252, 252))
card.paste(photo, (pad, pad))
mask = Image.new('L', card.size, 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, card.size[0] - 1, card.size[1] - 1), radius=24, fill=255)
bg.paste(card, ((W - card.size[0]) // 2, (H - card.size[1]) // 2), mask)

bg.save('og-image.jpg', 'JPEG', quality=88, optimize=True, progressive=True)
print(bg.size)
