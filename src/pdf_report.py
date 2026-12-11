
import os

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    PageBreak,
    KeepTogether
)


def generate_pdf_report(gemini_report, kpi_results):

    output_file = "Sales_Management_Report.pdf"

    doc = SimpleDocTemplate(
        output_file,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontSize=22,
        textColor=colors.HexColor("#17365D"),
        spaceAfter=15
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontSize=15,
        textColor=colors.HexColor("#1F4E78"),
        spaceBefore=15,
        spaceAfter=10
    )

    body_style = styles["BodyText"]

    story = []

    # TITLE
    story.append(Paragraph(
        "E-Commerce Sales Intelligence Report",
        title_style
    ))

    story.append(Paragraph(
        "Management Report | Year 2025",
        body_style
    ))

    story.append(Spacer(1, 25))

    # EXECUTIVE SUMMARY
    story.append(Paragraph(
        "1. Executive Summary",
        heading_style
    ))

    executive_summary = gemini_report["executive_summary"]

    story.append(Paragraph(
        str(executive_summary),
        body_style
    ))

    story.append(Spacer(1, 15))

    # BUSINESS INSIGHTS
    insight_sections = [
        ("2. Monthly Sales Analysis", "monthly_sales_analysis"),
        ("3. Geographical Analysis", "geographical_analysis"),
        ("4. Product and Category Analysis", "product_category_analysis"),
        ("5. Customer Analysis", "customer_analysis"),
        ("6. Payment Analysis", "payment_analysis"),
        ("7. Discount Analysis", "discount_analysis"),
        ("8. Order and Delivery Analysis", "order_delivery_analysis")
    ]

    for heading, key in insight_sections:

        story.append(Paragraph(heading, heading_style))

        content = gemini_report.get(key, "No information available.")

        story.append(Paragraph(
            str(content),
            body_style
        ))

        story.append(Spacer(1, 12))

    # CHARTS
    story.append(PageBreak())

    story.append(Paragraph(
        "9. Business Performance Charts",
        heading_style
    ))

    chart_files = [
        ("Monthly Revenue Trend", "charts/monthly_revenue_trend.png"),
        ("Regional Revenue Contribution", "charts/regional_revenue.png"),
        ("Top Products by Revenue", "charts/top_products_revenue.png"),
        ("Payment Method Revenue Share", "charts/payment_method_revenue.png"),
        ("Delivery Days Distribution", "charts/delivery_days_distribution.png"),
        ("Category Revenue Contribution", "charts/category_revenue.png")
    ]

    for chart_title, chart_path in chart_files:

        if os.path.exists(chart_path):

            chart_section = [
                Paragraph(chart_title, heading_style),
                Image(chart_path, width=6.2 * inch, height=3.2 * inch),
                Spacer(1, 15)
            ]

            story.append(KeepTogether(chart_section))

        else:
            story.append(Paragraph(
                f"Chart not found: {chart_title}",
                body_style
            ))

    # BUSINESS RISKS
    story.append(PageBreak())

    story.append(Paragraph(
        "10. Business Risks",
        heading_style
    ))

    for risk in gemini_report["business_risks"]:

        story.append(Paragraph(
            f"- {risk}",
            body_style
        ))

        story.append(Spacer(1, 8))

    # BUSINESS RECOMMENDATIONS
    story.append(Paragraph(
        "11. Business Recommendations",
        heading_style
    ))

    for recommendation in gemini_report["business_recommendations"]:

        story.append(Paragraph(
            f"- {recommendation}",
            body_style
        ))

        story.append(Spacer(1, 8))

    # CONCLUSION
    story.append(Paragraph(
        "12. Conclusion",
        heading_style
    ))

    story.append(Paragraph(
        str(gemini_report["conclusion"]),
        body_style
    ))

    # BUILD PDF
    doc.build(story)

    print("PDF Management Report generated successfully!")
    print("Saved as:", output_file)
