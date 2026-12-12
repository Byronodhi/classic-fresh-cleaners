import os
import re
from pypdf import PdfReader

pdf_path = r"C:\Users\Admin\.vscode\Agrivanta-Gallery-FINAL.pdf"
output_dir = "assets"

os.makedirs(output_dir, exist_ok=True)
reader = PdfReader(pdf_path)

count = 0
for page_num, page in enumerate(reader.pages, start=1):
    for idx, image_file in enumerate(page.images, start=1):
        # Clean the original image name so it's safe and web-friendly
        safe_name = re.sub(r"[^A-Za-z0-9._-]", "_", image_file.name)
        filename = f"page{page_num}_img{idx}_{safe_name}"
        out_path = os.path.join(output_dir, filename)

        with open(out_path, "wb") as f:
            f.write(image_file.data)

        print(f"Saved: {out_path}")
        count += 1

print(f"\nDone! Extracted {count} image(s) into '{output_dir}/'.")
