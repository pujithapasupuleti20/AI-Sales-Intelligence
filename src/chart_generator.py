
import matplotlib.pyplot as plt
import os
def generate_charts(kpi_results, gemini_report):
    os.makedirs("charts", exist_ok=True)
    chart_recommendations = gemini_report["chart_recommendations"]
    print("Total charts recommended:", len(chart_recommendations))
    for chart in chart_recommendations:
        chart_title = chart["chart_title"]
        kpi_module = chart["kpi_module"]
        # CHART 1: Monthly Revenue Trend
        if chart_title == "Monthly Revenue Trend":
            monthly_data = kpi_results[kpi_module]["Monthly Revenue"]
            plt.figure(figsize=(10, 5))
            plt.plot(
                monthly_data.index,
                monthly_data["Revenue"],
                marker="o"
            )
            plt.title(chart_title)
            plt.xlabel("Month")
            plt.ylabel("Revenue")
            plt.xticks(range(1, 13))
            plt.grid(True)
            plt.tight_layout()
            plt.savefig("charts/monthly_revenue_trend.png")
            plt.close()
        # CHART 2: Regional Revenue Contribution
        elif chart_title == "Regional Revenue Contribution":
            region_data = kpi_results[kpi_module]["Overall Region Revenue"]
            plt.figure(figsize=(9, 5))
            plt.bar(
                region_data.index,
                region_data["Revenue"]
            )
            plt.title(chart_title)
            plt.xlabel("Region")
            plt.ylabel("Revenue")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.savefig("charts/regional_revenue.png")
            plt.close()
        # CHART 3: Top Products by Revenue
        elif chart_title == "Top Products by Revenue":
            product_data = kpi_results[kpi_module]["Overall_Product_Revenue"]
            top_products = product_data.nlargest(10, "Revenue")
            plt.figure(figsize=(10, 6))
            plt.barh(
                top_products.index,
                top_products["Revenue"]
            )
            plt.title("Top 10 Products by Revenue")
            plt.xlabel("Revenue")
            plt.ylabel("Product")
            plt.gca().invert_yaxis()
            plt.tight_layout()
            plt.savefig("charts/top_products_revenue.png")
            plt.close()
        # CHART 4: Payment Method Revenue Share
        elif chart_title == "Payment Method Revenue Share":
            payment_data = kpi_results[kpi_module]["Overall Payment Data"]
            plt.figure(figsize=(8, 6))
            plt.pie(
                payment_data["Revenue"],
                labels=payment_data.index,
                autopct="%1.1f%%",
                startangle=90
            )
            plt.title(chart_title)
            plt.tight_layout()
            plt.savefig("charts/payment_method_revenue.png")
            plt.close()
        # CHART 5: Delivery Days Distribution
        elif chart_title == "Delivery Days Distribution":
            delivery_data = kpi_results[kpi_module]["Delivery Days Distribution"]
            plt.figure(figsize=(9, 5))
            plt.bar(
                delivery_data.index,
                delivery_data.values
            )
            plt.title(chart_title)
            plt.xlabel("Delivery Days")
            plt.ylabel("Order Count")
            plt.xticks(delivery_data.index)
            plt.tight_layout()
            plt.savefig("charts/delivery_days_distribution.png")
            plt.close()
        # CHART 6: Category Revenue Contribution
        elif chart_title == "Category Revenue Contribution":
            category_data = kpi_results[kpi_module]["Overall_Category_Revenue"]
            plt.figure(figsize=(8, 6))
            plt.pie(
                category_data["Revenue"],
                labels=category_data.index,
                autopct="%1.1f%%",
                startangle=90
            )
            plt.title(chart_title)
            plt.tight_layout()
            plt.savefig("charts/category_revenue.png")
            plt.close()
        else:
            print("Unknown chart recommendation:", chart_title)
            continue
        print("Chart generated:", chart_title)
    print("\nAll recommended charts processed successfully!")
