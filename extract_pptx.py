import io
from pptx import Presentation
import sys

pptx_path = sys.argv[1]
prs = Presentation(pptx_path)

with io.open("stage2_ashutosh.txt", "w", encoding="utf-8") as f:
    f.write(f"Slide width: {prs.slide_width}, height: {prs.slide_height}\n")
    f.write(f"Total slides: {len(prs.slides)}\n\n")
    
    for i, slide in enumerate(prs.slides):
        layout_name = slide.slide_layout.name if slide.slide_layout else "Unknown"
        f.write(f"=== Slide {i+1} (Layout: {layout_name}) ===\n")
        for shape in slide.shapes:
            f.write(f"  Shape: {shape.shape_type}, Name: {shape.name}\n")
            if hasattr(shape, "text") and shape.text.strip():
                f.write(f"  Text: {shape.text[:200]}\n")
            if shape.has_table:
                table = shape.table
                f.write(f"  TABLE: {table.rows.__len__()} rows x {len(table.columns)} cols\n")
                for row_idx, row in enumerate(table.rows):
                    cells = [cell.text for cell in row.cells]
                    f.write(f"    Row {row_idx}: {cells}\n")
        f.write("\n")

print("Done")
