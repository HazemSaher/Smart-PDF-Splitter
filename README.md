🚀 Smart PDF Splitter & Optimizer

An efficient, clean, and high-performance Python tool designed to split large PDF documents into manageable parts while significantly reducing file size using advanced optimization techniques.

🛠️ Key Features
- Smart Splitting:** Divide massive PDF files into custom-sized parts (e.g., 80 pages each) without data loss.
- Advanced Optimization:** Leverages `PyMuPDF` algorithms for:
    - **Garbage Collection:** Removing unused and duplicate objects.
    - **Object Deflation:** Compressing text and table streams.
    - **Image & Font Deflation:** Significantly reducing storage footprint by re-compressing embedded media and fonts.
- Clean Code Architecture:** Modular script designed for easy integration into automation workflows.

🚀 Getting Started

Prerequisites
Ensure you have Python installed and the required library:
```bash
pip install pymupdf
python SmartPartsCode.py
