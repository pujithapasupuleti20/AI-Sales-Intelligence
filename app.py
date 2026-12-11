
import streamlit as st
import pandas as pd
import hashlib
import json
import os
from pathlib import Path

from dotenv import load_dotenv

from src.data_loader import load_uploaded_data

from src.column_Standardization import (
    standardize_columns,
    validate_columns
)

from src.kpi_engine import (
    overall_sales,
    monthly_sales,
    geographical,
    product_analysis,
    customer_analysis,
    payment_analysis,
    discount_analysis,
    order_status_analysis,
    delivery_duration_analysis
)

from src.llm_summary import prepare_llm_summary
from src.chart_generator import generate_charts
from src.pdf_report import generate_pdf_report


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AI Sales Intelligence",
    page_icon="📊",
    layout="wide"
)

st.title("📊 AI Sales Intelligence Assistant")

st.write(
    "Your AI-powered sales analyst. Upload your sales dataset "
    "to receive business insights and a management PDF report."
)

st.divider()


# ==================================================
# KPI FUNCTION MAPPING
# ==================================================

KPI_FUNCTIONS = {
    "Overall Sales": overall_sales,
    "Monthly Sales": monthly_sales,
    "Geographical": geographical,
    "Product Analysis": product_analysis,
    "Customer Analysis": customer_analysis,
    "Order Status Analysis": order_status_analysis,
    "Delivery Duration Analysis": delivery_duration_analysis,
    "Payment Analysis": payment_analysis,
    "Discount Analysis": discount_analysis
}


# ==================================================
# REPORT CONFIGURATION
# ==================================================

REPORT_SECTIONS = [
    ("Executive Summary", "executive_summary"),
    ("Monthly Sales Analysis", "monthly_sales_analysis"),
    ("Geographical Analysis", "geographical_analysis"),
    ("Product and Category Analysis", "product_category_analysis"),
    ("Customer Analysis", "customer_analysis"),
    ("Payment Analysis", "payment_analysis"),
    ("Discount Analysis", "discount_analysis"),
    ("Order and Delivery Analysis", "order_delivery_analysis"),
    ("Conclusion", "conclusion")
]

REQUIRED_REPORT_KEYS = [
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


# ==================================================
# HELPER: REPORT CACHE
# ==================================================

def get_cached_report(file_hash):

    cache_dir = Path("report_cache")
    cache_dir.mkdir(exist_ok=True)

    cache_file = cache_dir / f"{file_hash}.json"

    if not cache_file.exists():
        return None

    try:
        with open(cache_file, "r", encoding="utf-8") as file:
            report = json.load(file)

        if not isinstance(report, dict):
            return None

        if not all(key in report for key in REQUIRED_REPORT_KEYS):
            return None

        return report

    except (json.JSONDecodeError, OSError):
        return None


def save_cached_report(file_hash, report):

    cache_dir = Path("report_cache")
    cache_dir.mkdir(exist_ok=True)

    cache_file = cache_dir / f"{file_hash}.json"

    with open(cache_file, "w", encoding="utf-8") as file:
        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False
        )


# ==================================================
# HELPER: CHART CONFIGURATION
# ==================================================

def prepare_chart_recommendations(kpi_results):

    chart_config = [
        {
            "chart_title": "Monthly Revenue Trend",
            "kpi_module": "Monthly Sales"
        },
        {
            "chart_title": "Regional Revenue Contribution",
            "kpi_module": "Geographical"
        },
        {
            "chart_title": "Top Products by Revenue",
            "kpi_module": "Product Analysis"
        },
        {
            "chart_title": "Payment Method Revenue Share",
            "kpi_module": "Payment Analysis"
        },
        {
            "chart_title": "Delivery Days Distribution",
            "kpi_module": "Delivery Duration Analysis"
        },
        {
            "chart_title": "Category Revenue Contribution",
            "kpi_module": "Product Analysis"
        }
    ]

    valid_charts = []

    for chart in chart_config:

        module = chart["kpi_module"]

        if module in kpi_results:

            valid_charts.append({
                "chart_title": chart["chart_title"],
                "chart_type": "bar",
                "kpi_module": module,
                "x_axis": "Available KPI dimension",
                "y_axis": "Revenue or count",
                "business_question": "How is business performance distributed?",
                "interpretation": "Generated from calculated KPI data."
            })

    return valid_charts


# ==================================================
# HELPER: DISPLAY BUSINESS REPORT IN CHAT
# ==================================================

def display_business_report(report):

    with st.chat_message("assistant"):

        st.markdown("## 📋 Business Intelligence Findings")

        for heading, key in REPORT_SECTIONS:

            st.markdown(f"### {heading}")

            st.write(report[key])

        st.markdown("### ⚠️ Business Risks")

        for index, risk in enumerate(
            report["business_risks"],
            start=1
        ):

            st.markdown(f"**{index}.** {risk}")

        st.markdown("### 💡 Business Recommendations")

        for index, recommendation in enumerate(
            report["business_recommendations"],
            start=1
        ):

            st.markdown(
                f"**{index}.** {recommendation}"
            )


# ==================================================
# CHATBOT INTRODUCTION
# ==================================================

with st.chat_message("assistant"):

    st.write(
        "Hello! 👋 Welcome to AI Sales Intelligence."
    )

    st.write(
        "Upload your e-commerce sales dataset. "
        "I will analyse your business performance, "
        "identify risks and recommendations, and generate "
        "a professional PDF management report."
    )

    st.info(
        "Supported formats: CSV, XLSX and XLS"
    )


# ==================================================
# DATASET UPLOAD
# ==================================================

uploaded_file = st.file_uploader(
    "Upload your e-commerce sales dataset",
    type=["csv", "xlsx", "xls"]
)


if uploaded_file is not None:

    try:

        # ------------------------------------------
        # DATASET FINGERPRINT
        # ------------------------------------------

        file_hash = hashlib.sha256(
            uploaded_file.getvalue()
        ).hexdigest()

        if st.session_state.get("file_hash") != file_hash:

            st.session_state["file_hash"] = file_hash

            st.session_state.pop("business_report", None)
            st.session_state.pop("pdf_bytes", None)
            st.session_state.pop("pdf_path", None)
            st.session_state.pop("analysis_complete", None)


        # ------------------------------------------
        # STEP 1: DATA LOADING
        # ------------------------------------------

        st.subheader("Step 1: Dataset Loading")

        df = load_uploaded_data(uploaded_file)

        st.success("Dataset loaded successfully!")

        st.write("File:", uploaded_file.name)

        st.write(
            f"Dataset contains {df.shape[0]:,} rows "
            f"and {df.shape[1]:,} columns."
        )


        # ------------------------------------------
        # STEP 2: COLUMN STANDARDIZATION
        # ------------------------------------------

        st.divider()

        st.subheader("Step 2: Column Standardization")

        df = standardize_columns(df)

        st.success(
            "Column standardization completed successfully!"
        )


        # ------------------------------------------
        # STEP 3: COLUMN VALIDATION
        # ------------------------------------------

        st.divider()

        st.subheader("Step 3: Column Validation")

        validation = validate_columns(df)

        module_validation = validation["Module Validation"]

        ready_modules = [
            module
            for module, details in module_validation.items()
            if details["Status"] == "Ready"
        ]

        unavailable_modules = [
            module
            for module, details in module_validation.items()
            if details["Status"] != "Ready"
        ]

        st.write(
            f"Available analysis modules: {len(ready_modules)}"
        )

        if unavailable_modules:

            with st.expander("View unavailable analysis modules"):

                for module in unavailable_modules:

                    details = module_validation[module]

                    st.warning(
                        f"{module}: Missing required columns."
                    )

                    st.write(
                        details.get("Missing Columns", [])
                    )

        else:

            st.success("All analysis modules are available.")


        # ------------------------------------------
        # STEP 4: GENERATE BUSINESS REPORT
        # ------------------------------------------

        st.divider()

        st.subheader("Step 4: AI Business Analysis")

        st.write(
            "Click below to analyse the dataset and generate "
            "your business intelligence report."
        )

        if st.button(
            "🚀 Generate Business Report & PDF",
            type="primary",
            use_container_width=True
        ):

            try:

                # ----------------------------------
                # CHECK REPORT CACHE
                # ----------------------------------

                cached_report = get_cached_report(file_hash)

                if cached_report is not None:

                    st.info(
                        "Using previously generated AI analysis. "
                        "No new Gemini API request is required."
                    )

                    gemini_report = cached_report

                else:

                    # ------------------------------
                    # KPI EXECUTION
                    # ------------------------------

                    kpi_results = {}
                    kpi_errors = {}

                    with st.spinner(
                        "Calculating business KPIs..."
                    ):

                        for module, function in KPI_FUNCTIONS.items():

                            module_status = module_validation.get(module)

                            if (
                                module_status is not None
                                and module_status["Status"] == "Ready"
                            ):

                                try:

                                    kpi_results[module] = function(df)

                                except Exception as error:

                                    kpi_errors[module] = str(error)

                    if not kpi_results:

                        raise ValueError(
                            "No KPI modules were executed successfully."
                        )


                    # ------------------------------
                    # PREPARE LLM SUMMARY
                    # ------------------------------

                    with st.spinner(
                        "Preparing business analysis data..."
                    ):

                        llm_summary = prepare_llm_summary(
                            kpi_results
                        )


                    # ------------------------------
                    # GEMINI ANALYSIS
                    # ------------------------------

                    with st.spinner(
                        "Gemini is analysing your business data..."
                    ):

                        load_dotenv()

                        from src.gemini_analysis import (
                            generate_business_report
                        )

                        gemini_report = generate_business_report(
                            llm_summary
                        )

                    save_cached_report(
                        file_hash,
                        gemini_report
                    )

                    st.session_state["kpi_errors"] = kpi_errors


                # ----------------------------------
                # CHART GENERATION
                # ----------------------------------

                with st.spinner(
                    "Generating business charts..."
                ):

                    # Recalculate KPIs for this dataset.
                    # This is needed even when Gemini report is cached.

                    kpi_results = {}

                    for module, function in KPI_FUNCTIONS.items():

                        module_status = module_validation.get(module)

                        if (
                            module_status is not None
                            and module_status["Status"] == "Ready"
                        ):

                            try:
                                kpi_results[module] = function(df)

                            except Exception:
                                continue


                    charts_dir = Path("charts")
                    charts_dir.mkdir(exist_ok=True)

                    # Remove old chart images to avoid
                    # inserting charts from a previous dataset.

                    for old_chart in charts_dir.glob("*.png"):
                        old_chart.unlink()


                    chart_report = dict(gemini_report)

                    chart_report["chart_recommendations"] = (
                        prepare_chart_recommendations(kpi_results)
                    )

                    if chart_report["chart_recommendations"]:

                        generate_charts(
                            kpi_results,
                            chart_report
                        )

                    else:

                        st.warning(
                            "No chart modules are available for this dataset."
                        )


                # ----------------------------------
                # PDF GENERATION
                # ----------------------------------

                with st.spinner(
                    "Generating management PDF report..."
                ):

                    generate_pdf_report(
                        gemini_report,
                        kpi_results
                    )

                    pdf_path = "Sales_Management_Report.pdf"

                    if not os.path.exists(pdf_path):

                        raise FileNotFoundError(
                            "PDF report was not generated."
                        )

                    with open(pdf_path, "rb") as file:

                        pdf_bytes = file.read()


                # ----------------------------------
                # SAVE SESSION RESULTS
                # ----------------------------------

                st.session_state["business_report"] = gemini_report

                st.session_state["pdf_bytes"] = pdf_bytes

                st.session_state["pdf_path"] = pdf_path

                st.session_state["analysis_complete"] = True

                st.success(
                    "Business analysis and PDF report generated successfully!"
                )


            except Exception as error:

                st.error(
                    f"Report generation failed: {error}"
                )


        # ------------------------------------------
        # STEP 5: DISPLAY FINDINGS IN CHAT
        # ------------------------------------------

        if (
            st.session_state.get("analysis_complete")
            and st.session_state.get("file_hash") == file_hash
        ):

            st.divider()

            st.subheader("Step 5: AI Business Findings")

            display_business_report(
                st.session_state["business_report"]
            )


            # --------------------------------------
            # STEP 6: PDF DOWNLOAD
            # --------------------------------------

            st.divider()

            st.subheader("Step 6: Management PDF Report")

            st.success(
                "Your management report is ready!"
            )

            st.download_button(
                label="📄 Download Sales Management Report",
                data=st.session_state["pdf_bytes"],
                file_name="Sales_Management_Report.pdf",
                mime="application/pdf",
                use_container_width=True
            )


    except Exception as error:

        st.error(
            f"Dataset processing failed: {error}"
        )


else:

    st.info(
        "Please upload your CSV or Excel sales dataset to begin."
    )
