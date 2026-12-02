# add_data_windows/save_invoice_pdf.py
import os
import re
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from db_config.db_operations import generate_unique_invoice_code


def save_invoice_as_pdf(invoice_data, output_dir):
    safe_customer_name = re.sub(r'[\\/*?:"<>|]', "_", str(invoice_data.get("customer_name", "_")))
    safe_date = re.sub(r'[\\/*?:"<>|]', "_", str(invoice_data.get("current_date", "")))

    os.makedirs(output_dir, exist_ok=True)

    invoice_code = generate_unique_invoice_code()
    file_path = os.path.join(output_dir, f"Invoice_{invoice_code}_{safe_date}.pdf")

    pdf = SimpleDocTemplate(
        file_path,
        pagesize=A4,
        rightMargin=20,
        leftMargin=20,
        topMargin=30,
        bottomMargin=30,
    )
    width, _ = A4
    elements = []

    styles = getSampleStyleSheet()
    title_style = styles["Title"]
    normal_style = styles["Normal"]

    # Cell paragraph style for wrapping long names cleanly
    cell_style = ParagraphStyle(
        "InvoiceCell",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9,
        leading=12,
        alignment=TA_CENTER,
        wordWrap="CJK",
    )
    header_style = ParagraphStyle(
        "InvoiceHeader",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=10,
        leading=13,
        alignment=TA_CENTER,
    )

    # Company title and invoice header/totals (same fields as before)
    elements.append(Paragraph("Mohsin Traders", title_style))
    elements.append(Spacer(1, 12))

    elements.append(Paragraph(f"Customer Name: {invoice_data['customer_name']}", normal_style))
    elements.append(Paragraph(f"Invoice Date: {invoice_data['current_date']}", normal_style))
    elements.append(Paragraph(f"Grand Total: {float(invoice_data['grand_total']):.2f}", normal_style))
    elements.append(Paragraph(f"Discount: {float(invoice_data['discount']):.2f}", normal_style))
    elements.append(Paragraph(f"Receiving Amount: {float(invoice_data['receiving_amount']):.2f}", normal_style))
    elements.append(Paragraph(f"Remaining Amount: {float(invoice_data['remaining_amount']):.2f}", normal_style))
    elements.append(Spacer(1, 24))

    # Invoice items table with wrapped Paragraph cells
    table_data = [[
        Paragraph("Product", header_style),
        Paragraph("Company", header_style),
        Paragraph("Quantity", header_style),
        Paragraph("Price", header_style),
        Paragraph("Total", header_style),
    ]]

    for item in invoice_data["items"]:
        table_data.append([
            Paragraph(str(item["product_name"]), cell_style),
            Paragraph(str(item["company"]), cell_style),
            Paragraph(str(item["quantity"]), cell_style),
            Paragraph(f"{float(item['sell_price']):.2f}", cell_style),
            Paragraph(f"{float(item['total_price']):.2f}", cell_style),
        ])

    usable_width = width - 40  # A4 width minus leftMargin (20) and rightMargin (20)
    col_widths = [
        usable_width * 0.36,  # Product (wider for long names)
        usable_width * 0.18,  # Company
        usable_width * 0.13,  # Quantity
        usable_width * 0.16,  # Price
        usable_width * 0.17,  # Total
    ]

    table = Table(table_data, colWidths=col_widths, repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("BACKGROUND", (0, 1), (-1, -1), colors.beige),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    elements.append(table)

    pdf.build(elements)
    return file_path