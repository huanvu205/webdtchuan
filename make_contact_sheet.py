from pathlib import Path
from PIL import Image, ImageDraw

folder = Path('presentation_preview_final')
files = sorted(folder.glob('Slide*.PNG'), key=lambda p: int(p.stem[5:]))
sheet = Image.new('RGB', (1360, 210 * ((len(files) + 3) // 4)), (225, 225, 225))
for i, path in enumerate(files):
    image = Image.open(path).convert('RGB')
    image.thumbnail((320, 180))
    tile = Image.new('RGB', (340, 210), 'white')
    tile.paste(image, ((340-image.width)//2, 5))
    ImageDraw.Draw(tile).text((12, 188), path.stem, fill='black')
    sheet.paste(tile, ((i % 4) * 340, (i // 4) * 210))
sheet.save(folder / 'contact_sheet.jpg', quality=90)
print('rendered', len(files), 'contact sheet', sheet.size)
