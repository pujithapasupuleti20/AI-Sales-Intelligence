import pandas as pd
import numpy as np
def make_json_serializable(data):
    if isinstance(data, pd.DataFrame):
        return [
            make_json_serializable(row)
            for row in data.reset_index().to_dict(orient="records")
        ]
    elif isinstance(data, pd.Series):
        return {
            str(key): make_json_serializable(value)
            for key, value in data.items()
        }
    elif isinstance(data, dict):
        return {
            str(key): make_json_serializable(value)
            for key, value in data.items()
        }
    elif isinstance(data, (list, tuple)):
        return [make_json_serializable(item) for item in data]
    elif isinstance(data, (np.integer, np.floating)):
        return data.item()
    elif isinstance(data, np.ndarray):
        return data.tolist()
    elif isinstance(data, (pd.Timestamp,)):
        return data.isoformat()
    elif isinstance(data, float) and np.isnan(data):
        return None
    else:
        return data
def prepare_customer_llm_summary(customer_kpis):
    return {
        "Total Customers": customer_kpis["Total Customers"],
        "Repeat Customer Count": customer_kpis["Repeat Customer Count"],
        "Repeat Customer Rate": round(float(customer_kpis["Repeat Customer Rate"]), 2),
        "Revenue Per Customer": round(float(customer_kpis["Revenue Per Customer"]), 2),
        "Average Orders Per Customer": round(float(customer_kpis["Average Orders Per Customer"]), 2),
        "Top 5 Revenue Customers": make_json_serializable(customer_kpis["Top 5 Revenue Customers"]),
        "Top 5 Order Customers": make_json_serializable(customer_kpis["Top 5 Order Customers"])
    }

def prepare_llm_summary(kpi_results):
    llm_summary = {}
    for module, results in kpi_results.items():
        if module == "Customer Analysis":
            llm_summary[module] = prepare_customer_llm_summary(results)
        elif module == "Delivery Duration Analysis":
            llm_summary[module] = {
                key: make_json_serializable(value)
                for key, value in results.items()
                if key != "Delivery Date Validation"
            }
        else:
            llm_summary[module] = make_json_serializable(results)
    return llm_summary

