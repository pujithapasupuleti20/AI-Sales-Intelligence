import json
import os
from google import genai
from google.genai import types
from google.genai import errors
import streamlit as st
API_KEY = st.secrets.get("GEMINI_API_KEY",os.getenv("GEMINI_API_KEY"))
if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Set the API key in your terminal."
    )
client = genai.Client(api_key=API_KEY)
MODEL_NAME = "gemini-3.5-flash-lite"
REPORT_FILE = "gemini_report.json"
REQUIRED_KEYS = [
    "executive_summary",
    "monthly_sales_analysis",
    "geographical_analysis",
    "product_category_analysis",
    "customer_analysis",
    "payment_analysis",
    "discount_analysis",
    "order_delivery_analysis",
    "business_risks",
    "business_recommendations",
    "chart_recommendations",
    "conclusion"
]
REQUIRED_CHART_KEYS = [
    "chart_title",
    "chart_type",
    "kpi_module",
    "x_axis",
    "y_axis",
    "business_question",
    "interpretation"
]

ALLOWED_CHART_TYPES = [
    "bar",
    "line",
    "pie",
    "scatter",
    "histogram"
]
def validate_report(report):
    if not isinstance(report, dict):
        raise ValueError("Gemini response must be a JSON object.")
    missing_keys = [
        key for key in REQUIRED_KEYS
        if key not in report
    ]
    if missing_keys:
        raise ValueError(
            f"Missing report sections: {missing_keys}"
        )
    text_fields = [
        "executive_summary",
        "monthly_sales_analysis",
        "geographical_analysis",
        "product_category_analysis",
        "customer_analysis",
        "payment_analysis",
        "discount_analysis",
        "order_delivery_analysis",
        "conclusion"
    ]
    for field in text_fields:
        if not isinstance(report[field], str) or not report[field].strip():
            raise ValueError(
                f"{field} must contain a non-empty string."
            )
    list_fields = [
        "business_risks",
        "business_recommendations",
        "chart_recommendations"
    ]
    for field in list_fields:
        if not isinstance(report[field], list):
            raise ValueError(
                f"{field} must be a list."
            )
    for index, chart in enumerate(report["chart_recommendations"]):

        if not isinstance(chart, dict):
            raise ValueError(
                f"Chart recommendation {index + 1} must be an object."
            )
        missing_chart_keys = [
            key for key in REQUIRED_CHART_KEYS
            if key not in chart
        ]
        if missing_chart_keys:
            raise ValueError(
                f"Chart {index + 1} missing fields: {missing_chart_keys}"
            )
        if chart["chart_type"] not in ALLOWED_CHART_TYPES:
            raise ValueError(
                f"Unsupported chart type in chart {index + 1}: "
                f"{chart['chart_type']}"
            )
    return report
# ==================================================
# 4. GENERATE BUSINESS REPORT
# ==================================================

def generate_business_report(kpi_summary):

    kpi_json = json.dumps(
        kpi_summary,
        indent=2,
        ensure_ascii=False,
        allow_nan=False
    )

    prompt = f"""
You are a Senior Business Intelligence Analyst.

Prepare a professional 2025 E-Commerce Sales
Intelligence Report for company management.

KPI DATA:
{kpi_json}

Return a structured JSON report with these sections:

1. executive_summary
Explain overall business performance using actual KPI values.

2. monthly_sales_analysis
Explain monthly trends, highest and lowest performing months.

3. geographical_analysis
Compare state, city and regional performance.

4. product_category_analysis
Explain product and category performance.

5. customer_analysis
Explain customer behaviour and repeat purchasing.

6. payment_analysis
Explain payment method performance.

7. discount_analysis
Explain discount patterns and business implications.

8. order_delivery_analysis
Explain order status, cancellations, returns and delivery duration.

9. business_risks
Identify evidence-based business risks.

10. business_recommendations
Provide practical, prioritized recommendations.

11. chart_recommendations
Recommend approximately 5 to 8 useful charts.

For EACH chart return:

- chart_title
- chart_type (bar, line, pie, scatter, histogram)
- kpi_module (exact KPI module name)
- x_axis (exact available metric)
- y_axis (exact available metric)
- business_question
- interpretation

Recommend only charts that can be created from supplied KPI data.

12. conclusion
Summarize the business position and management priorities.

IMPORTANT RULES:

- Use only supplied KPI data.
- Never invent values or trends.
- Never invent KPI modules or metric names.
- Do not assume causation.
- Distinguish recorded order amount from realized revenue.
- Mention missing information where relevant.
- Write clear professional business English.
- Recommendations must be specific and actionable.
- Avoid duplicate charts.
- Do not generate chart images, Python code or HTML.
- Return only valid JSON.

Use this exact JSON structure:

{{
    "executive_summary": "",
    "monthly_sales_analysis": "",
    "geographical_analysis": "",
    "product_category_analysis": "",
    "customer_analysis": "",
    "payment_analysis": "",
    "discount_analysis": "",
    "order_delivery_analysis": "",
    "business_risks": [],
    "business_recommendations": [],
    "chart_recommendations": [
        {{
            "chart_title": "",
            "chart_type": "",
            "kpi_module": "",
            "x_axis": "",
            "y_axis": "",
            "business_question": "",
            "interpretation": ""
        }}
    ],
    "conclusion": ""
}}
"""

    # ==================================================
    # 5. GEMINI API REQUEST
    # ==================================================

    try:

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                max_output_tokens=12000
            )
        )

    except errors.APIError as e:

        print(f"\nGemini API Error: {e.code}")

        if e.code == 400:
            raise RuntimeError(
                "Invalid request. Check model and API configuration."
            ) from e

        elif e.code in (401, 403):
            raise RuntimeError(
                "API authentication or permission failed."
            ) from e

        elif e.code == 404:
            raise RuntimeError(
                "Gemini model not found. Verify MODEL_NAME."
            ) from e

        elif e.code == 429:
            raise RuntimeError(
                "Gemini API quota or rate limit exceeded. "
                "Check your usage and try later."
            ) from e

        elif e.code in (500, 502, 503, 504):
            raise RuntimeError(
                "Gemini server temporarily unavailable. "
                "Please try again later."
            ) from e

        else:
            raise RuntimeError(
                f"Unexpected Gemini API error: {e}"
            ) from e

    except TimeoutError as e:

        raise RuntimeError(
            "Gemini request timed out. Please try again later."
        ) from e

    # ==================================================
    # 6. RESPONSE VALIDATION
    # ==================================================

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    try:

        report = json.loads(response.text)

    except json.JSONDecodeError as e:

        raise ValueError(
            f"Gemini returned invalid JSON: {e}"
        ) from e

    # Validate report structure
    report = validate_report(report)

    # ==================================================
    # 7. SAVE SUCCESSFUL RESPONSE
    # ==================================================

    with open(REPORT_FILE, "w", encoding="utf-8") as f:

        json.dump(
            report,
            f,
            indent=4,
            ensure_ascii=False,
            allow_nan=False
        )

    print("\nGemini business report generated successfully!")

    print(f"Report saved as: {REPORT_FILE}")

    return report


# ==================================================
# 8. LOAD EXISTING REPORT
# ==================================================

def load_saved_report():

    if not os.path.exists(REPORT_FILE):
        return None

    try:

        with open(REPORT_FILE, "r", encoding="utf-8") as f:
            report = json.load(f)

        return validate_report(report)

    except (json.JSONDecodeError, ValueError, TypeError):

        print("Existing Gemini report is invalid.")

        return None
