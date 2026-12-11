from data_loader import load_data
from column_Standardization import standardize_columns, validate_columns
from llm_summary import prepare_llm_summary
import json
from gemini_analysis import generate_business_report
from chart_generator import generate_charts
from pdf_report import generate_pdf_report
from email_sender import send_email
from kpi_engine import (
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
file_path = r"C:\Users\pujitha pasupuleti\Documents\mini_pro\data\ecommerce_sales_orders_2025_typed_dates.xlsx"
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
def main():
    print("\n===== DATA LOADING =====")
    df = load_data(file_path)
    print("Dataset loaded:", df.shape)
    print("\n===== COLUMN STANDARDIZATION =====")
    df = standardize_columns(df)
    print("Standardized columns:")
    print(df.columns.tolist())
    print("\n===== COLUMN VALIDATION =====")
    validation = validate_columns(df)
    print("\nModule Status:")
    for module, details in validation["Module Validation"].items():
        print(f"{module}: {details}")
    print("Missing Standard Columns:", validation["Missing Standard Columns"])
    print("Extra Columns:", validation["Extra Columns"])
    print("\n===== KPI EXECUTION =====")
    results = {}
    for module, function in KPI_FUNCTIONS.items():
        module_status = validation["Module Validation"][module]
        if module_status["Status"] == "Ready":
            try:
                results[module] = function(df)
                print(f"{module}: SUCCESS")
            except Exception as e:
                print(f"{module}: FAILED - {e}")
        else:
            print(f"{module}: SKIPPED - Missing columns")
    print("\n===== KPI RESULTS =====")
    for module, result in results.items():
        print(f"\n--- {module} ---")
        print(result)
    print("\n===== PREPARING LLM SUMMARY =====")
    llm_summary = prepare_llm_summary(results)
    print("\n===== JSON VALIDATION =====")

    required_modules = [
    "Overall Sales",
    "Monthly Sales",
    "Geographical",
    "Product Analysis",
    "Customer Analysis",
    "Order Status Analysis",
    "Delivery Duration Analysis",
    "Payment Analysis",
    "Discount Analysis"
]

    missing_modules = [
    module for module in required_modules
    if module not in llm_summary
]

    if not missing_modules:
        print("SUCCESS: All 9 KPI modules are available")
    else:
        print("WARNING: Missing KPI modules:", missing_modules)

    print("Total KPI Modules:", len(llm_summary))
    print("LLM Summary Prepared Successfully")
    llm_json = json.dumps(
        llm_summary,
        indent=4,
        allow_nan=False
    )
    print("\n===== LLM SUMMARY OUTPUT =====")
    print(llm_json)
    print("\n===== GEMINI BUSINESS ANALYSIS =====")

    gemini_report = generate_business_report(llm_summary)

    with open("gemini_report.json", "w", encoding="utf-8") as f:
        json.dump(
            gemini_report,
            f,
            indent=4,
            ensure_ascii=False
        )

    print("Gemini analysis completed successfully!")
    print("Report saved as gemini_report.json")

    print("\n===== EXECUTIVE SUMMARY =====")
    print(gemini_report["executive_summary"])

    print("\n===== KEY INSIGHTS =====")
    print("Monthly Sales:", gemini_report["monthly_sales_analysis"])
    print("Geographical:", gemini_report["geographical_analysis"])
    print("Product & Category:", gemini_report["product_category_analysis"])
    print("Customer:", gemini_report["customer_analysis"])
    print("Payment:", gemini_report["payment_analysis"])
    print("Discount:", gemini_report["discount_analysis"])
    print("Order & Delivery:", gemini_report["order_delivery_analysis"])

    print("\n===== BUSINESS RISKS =====")
    for risk in gemini_report["business_risks"]:
        print(risk)

    print("\n===== BUSINESS RECOMMENDATIONS =====")
    for recommendation in gemini_report["business_recommendations"]:
        print(recommendation)

    print("\n===== CHART RECOMMENDATIONS =====")
    for chart in gemini_report["chart_recommendations"]:
        print(chart)

    print("\nGemini report saved successfully!")
    print("\n===== CHART GENERATION =====")
    generate_charts(results, gemini_report)
    print("\n===== PDF GENERATION =====")
    generate_pdf_report(gemini_report, results)
    pdf_path = "Sales_Management_Report.pdf"

    receiver_email = input("Enter receiver email: ")
    subject = input("Enter email subject: ")
    body = input("Enter email message: ")
    confirmation = input("Send report? (yes/no): ")
    if confirmation.lower().strip() == "yes":
        result = send_email(
            receiver_email,
            pdf_path,
            subject,
            body
        )
        print(result)
    else:
        print("Email sending cancelled.")

if __name__ == "__main__":
    main()



