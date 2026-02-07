# PDF Conversion Guide

## Convert Your Markdown Report to PDF

Your professional data analytics report is ready to be converted to PDF format. Choose one of the methods below based on your preferences and available tools.

---

## **Method 1: Using Pandoc (Recommended for Best Results)**

### Installation
```bash
# On Windows (using Chocolatey)
choco install pandoc miktex

# OR download from: https://github.com/jgm/pandoc/releases/latest
```

### Convert to PDF
```bash
pandoc TIPS_DATA_ANALYSIS_REPORT.md -o TIPS_Analysis_Report.pdf \
  --toc \
  --number-sections \
  --variable urlcolor=cyan \
  --variable fontsize=11pt \
  --variable geometry:margin=1in
```

### With Custom HTML Template (For Professional Styling)
```bash
pandoc TIPS_DATA_ANALYSIS_REPORT.md \
  --from markdown \
  --to html \
  -o report.html
# Then open report.html in browser and print as PDF (Ctrl+P → Save as PDF)
```

---

## **Method 2: Using VS Code Extension (Easiest)**

### Step 1: Install Extension
1. Open VS Code
2. Go to Extensions (Ctrl+Shift+X)
3. Search for "**Markdown PDF**" by yzane
4. Click Install

### Step 2: Convert to PDF
1. Open `TIPS_DATA_ANALYSIS_REPORT.md` in VS Code
2. Right-click on the file tab
3. Select "**Markdown PDF: Export (pdf)**"
4. File will be saved in the same directory

**Note:** This is the fastest method and works great for markdown files with images.

---

## **Method 3: Using Print to PDF (Browser)**

### Step 1: Convert Markdown to HTML
```bash
# Using Pandoc
pandoc TIPS_DATA_ANALYSIS_REPORT.md -o report.html
```

### Step 2: Open and Print
1. Open `report.html` in your web browser
2. Press **Ctrl+P** (or Cmd+P on Mac)
3. Select "Save as PDF"
4. Choose location and filename

---

## **Method 4: Using Python (Advanced)**

### Install Required Package
```bash
pip install markdown-to-pdf
```

### Convert
```python
from markdown_to_pdf.md_to_pdf import MdToPdf

MdToPdf(
    md_file_path="TIPS_DATA_ANALYSIS_REPORT.md",
    css_file_path=None,
    output_file_path="TIPS_Analysis_Report.pdf"
).convert()
```

---

## **Method 5: Using Online Tools (No Installation)**

If you prefer not to install anything:

1. Go to [Pandoc Online](https://pandoc.org/try/)
2. Paste your markdown content
3. Select "Markdown" → "PDF"
4. Download the PDF

Or:
1. Upload to [Markdown to PDF Online](https://md2pdf.netlify.app/)
2. Download the generated PDF

---

## **Recommended Settings for Professional Output**

### For Pandoc:
```bash
pandoc TIPS_DATA_ANALYSIS_REPORT.md \
  --pdf-engine=xelatex \
  --variable mainfont="Calibri" \
  --variable fontsize=11pt \
  --variable geometry:margin=1in \
  --toc \
  --number-sections \
  -o TIPS_Analysis_Report.pdf
```

### For VS Code Markdown PDF Extension:
Edit `.vscode/settings.json`:
```json
{
  "markdown-pdf.width": "8.5in",
  "markdown-pdf.height": "11in",
  "markdown-pdf.margin.top": "0.5in",
  "markdown-pdf.margin.bottom": "0.5in",
  "markdown-pdf.margin.left": "0.75in",
  "markdown-pdf.margin.right": "0.75in"
}
```

---

## **Troubleshooting**

### Images Not Appearing in PDF
- **Solution:** Ensure the `plots/` directory is in the same location as the markdown file
- Use absolute paths if necessary

### Pandoc Not Found
- **Solution:** Install via Chocolatey (Windows): `choco install pandoc`
- Or download from: https://github.com/jgm/pandoc/releases

### PDF Too Large
- **Solution:** Compress images using: `convert image.png -quality 85 image-compressed.png`

---

## **Quick Start Command**

For Windows users (if Pandoc is installed):
```cmd
pandoc TIPS_DATA_ANALYSIS_REPORT.md -o TIPS_Analysis_Report.pdf --toc --number-sections
```

For Mac/Linux:
```bash
pandoc TIPS_DATA_ANALYSIS_REPORT.md -o TIPS_Analysis_Report.pdf --toc --number-sections
```

---

## **File Contents**

Your PDF will include:
- ✅ Executive Summary
- ✅ Data Composition Report (with statistics)
- ✅ Data Distribution Report (with 3 plots)
- ✅ Data Comparison Report (with 4 comparison plots)
- ✅ Data Relationship Report (with 3 relationship plots)
- ✅ Key Findings & Recommendations
- ✅ All 12 embedded visualization plots
- ✅ Professional formatting with table of contents

---

## **Final Checklist Before Converting**

- ☑️ Markdown file: `TIPS_DATA_ANALYSIS_REPORT.md` ✓
- ☑️ Plots directory: `plots/` (with 12 PNG files) ✓
- ☑️ All files in same workspace directory ✓
- ☑️ Pandoc or alternative tool installed ✓
- ☑️ Ready to convert! 🎉

---

**Need Help?** If images don't appear in the PDF:
1. Check that `plots/` folder is in the workspace root
2. Verify image file names match the markdown references
3. Try converting to HTML first as a test

---

Generated: February 7, 2026  
Report Format: Markdown → PDF  
Total Report Size: ~5000 words + 12 visualizations
