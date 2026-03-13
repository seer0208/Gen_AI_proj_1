
import os
from PIL import Image

pairs = [
    ('results/ae_clean', 'combined/ae_clean', 4, 5),
    ('results/ae_noisy', 'combined/ae_noisy', 4, 5),
    ('results/vae_clean', 'combined/vae_clean', 4, 5),
    ('results/vae_noisy', 'combined/vae_noisy', 4, 5),
]

for src_dir, dst_dir, rows, cols in pairs:
    filenames = sorted([f for f in os.listdir(src_dir) if f.endswith('.png')])
    if not filenames:
        print(f'No PNGs found in {src_dir}')
        continue
    os.makedirs(dst_dir, exist_ok=True)

    images = [Image.open(os.path.join(src_dir, name)) for name in filenames]
    widths, heights = zip(*(img.size for img in images))
    cell_w, cell_h = max(widths), max(heights)

    grid_w = cols * cell_w
    grid_h = rows * cell_h

    grid = Image.new('RGB', (grid_w, grid_h), color=(0, 0, 0))

    for idx, img in enumerate(images):
        r = idx // cols
        c = idx % cols
        x = c * cell_w
        y = r * cell_h
        grid.paste(img, (x, y))

    out_path = os.path.join(dst_dir, 'combined.png')
    grid.save(out_path)
    print(f'Saved {out_path}')

