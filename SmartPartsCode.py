import fitz
import os

# --- إعدادات الملف والمسارات ---
# ضع مسار المجلد الذي يحتوي على الملف هنا
base_dir = r"C:\Users\YourName\Documents" 
# ضع اسم الملف كاملاً مع الصيغة هنا
file_name = "Large_Document.pdf"

input_pdf = os.path.join(base_dir, file_name)
output_folder = os.path.join(base_dir, "Optimized_Parts")

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

def split_and_optimize_pdf(input_path, output_dir, pages_per_part=100):
    """
    تقسيم ملفات PDF الضخمة إلى أجزاء أصغر مع تطبيق تقنيات ضغط متقدمة.
    """
    if not os.path.exists(input_path):
        print("❌ الخطأ: الملف غير موجود في المسار المحدد!")
        return

    doc = fitz.open(input_path)
    total_pages = len(doc)
    part_num = 1
    
    print(f"🚀 جاري معالجة الملف... (إجمالي الصفحات: {total_pages})")

    for i in range(0, total_pages, pages_per_part):
        start = i
        end = min(i + pages_per_part - 1, total_pages - 1)
        
        current_part = fitz.open()
        current_part.insert_pdf(doc, from_page=start, to_page=end)
        
        output_path = os.path.join(output_dir, f"Document_Part_{part_num}.pdf")
        
        # تحسين حجم الملف الناتج باستخدام خوارزميات ضغط متقدمة
        current_part.save(
            output_path, 
            garbage=4,             # إزالة الكائنات غير المستخدمة
            deflate=True,          # ضغط النصوص والجداول
            clean=True,            # تنظيف هيكلية الصفحات
            deflate_images=True,   # تقليل حجم الصور المدمجة
            deflate_fonts=True,    # ضغط الخطوط المستخدمة
            pretty=False           # تقليل حجم كود الملف البرمجي
        )
        
        actual_size = os.path.getsize(output_path) / (1024 * 1024)
        print(f"✅ تم حفظ الجزء {part_num}: صفحات ({start+1}-{end+1}) | الحجم: {actual_size:.2f} MB")
        
        current_part.close()
        part_num += 1

    doc.close()
    print(f"\n✨ اكتملت العملية بنجاح! جميع الأجزاء موجودة في: {output_folder}")

if __name__ == "__main__":
    # يمكنك تغيير عدد الصفحات لكل جزء من هنا (مثلاً 50 أو 100 صفحة)
    split_and_optimize_pdf(input_pdf, output_folder, pages_per_part=80)