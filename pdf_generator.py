import os
import webbrowser
import pandas as pd

from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont


# Создаем папку output
os.makedirs("output", exist_ok=True)

# Подключаем шрифт Windows для русского языка
font_path = r"C:\Windows\Fonts\arial.ttf"
pdfmetrics.registerFont(TTFont("Arial", font_path))

# Читаем CSV
# Файл в data/products.csv закодирован в cp1251 и разделен точкой с запятой
df = pd.read_csv("data/products.csv", sep=";", encoding="utf-8")

for index, row in df.iterrows():

    pdf_name = f"receipt_{index+1}.pdf"
    pdf_path = os.path.join("output", pdf_name)

    c = canvas.Canvas(pdf_path)

    c.setFont("Arial", 18)
    c.drawString(200, 800, "ЧЕК")

    c.setFont("Arial", 12)
    c.drawString(100, 730, f"Товар: {row['product']}")
    c.drawString(100, 700, f"Цена: {row['price']} руб.")
    c.drawString(100, 670, f"Количество: {row['qty']}")

    c.save()

    print(f"Создан {pdf_name}")

# Открываем первый PDF
first_pdf = os.path.abspath("output/receipt_1.pdf")

if os.path.exists(first_pdf):
    webbrowser.open(first_pdf)

print("Готово!")