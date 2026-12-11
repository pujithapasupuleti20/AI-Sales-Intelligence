def overall_sales(df):
    Total_Order_Amount=df["Order_Amount"].sum()
    Total_Orders=df["Order_ID"].nunique()
    Total_Customers=df["Customer_ID"].nunique()
    Total_Quantity_Sold=df["Quantity"].sum()
    gross_sales = (df["Quantity"] * df["Unit_Price"]).sum()
    Total_Discount=gross_sales-Total_Order_Amount
    AOV=Total_Order_Amount/Total_Orders
    Recorded_Order_Amount = df["Order_Amount"].sum()
    Delivered_Order_Amount = df.loc[df["Order_Status"] == "Delivered", "Order_Amount"].sum()
    Cancelled_Order_Amount = df.loc[df["Order_Status"] == "Cancelled", "Order_Amount"].sum()
    Returned_Order_Amount = df.loc[df["Order_Status"] == "Returned", "Order_Amount"].sum()
    return{
        "Total Sales":Total_Order_Amount,
        "Total Orders":Total_Orders,
        "Total Customers":Total_Customers,
        "Total Quantity Sold":Total_Quantity_Sold,
        "Gross Sales":gross_sales,
        "Total Discount":Total_Discount,
        "AOV":AOV,
        "Recorded Order Amount": Recorded_Order_Amount,
        "Delivered Order Amount": Delivered_Order_Amount,
        "Cancelled Order Amount": Cancelled_Order_Amount,
        "Returned Order Amount": Returned_Order_Amount
    }
#*************Monthly Sales*************
def monthly_sales(df):
    df["Month"] = df["Order_Date"].dt.month
    monthly_revenue = (df.groupby("Month").agg(Revenue=("Order_Amount", "sum")))
    monthly_orders=(df.groupby("Month").agg(Orders=("Order_ID","nunique")))
    monthly_quantity_sold=(df.groupby("Month").agg(Quantity_Sold=("Quantity","sum")))
    monthly_aov=monthly_revenue["Revenue"]/monthly_orders["Orders"]
    monthly_sales=df.groupby(df["Order_Date"].dt.month)["Order_Amount"].sum()
    mom_growth=monthly_sales.pct_change()*100
    Highest_sales_month={
        "Month":monthly_revenue["Revenue"].idxmax(),
        "Sales":monthly_revenue["Revenue"].max()
    }
    Lowest_sales_month={
        "Month":monthly_revenue["Revenue"].idxmin(),
        "Sales":monthly_revenue["Revenue"].min()
    }
    return{
        "Monthly Revenue":monthly_revenue,
        "Monthly Orders":monthly_orders,
        "Quantity Sold Per Month":monthly_quantity_sold,
        "Average order value per month":monthly_aov,
        "Total Sales per month":monthly_sales,
        "MOM Growth %":mom_growth,
        "Highest Sales Month":Highest_sales_month,
        "Lowest Sales Month":Lowest_sales_month
    }
#**************Geographical_KPI's********************
def geographical(df):
    State_Revenue=df.groupby("State").agg(Revenue=("Order_Amount","sum")).sort_values(by="Revenue",ascending=False)
    City_Revenue=df.groupby("City").agg(Revenue=("Order_Amount","sum")).sort_values(by="Revenue",ascending=False)
    Region_Revenue=df.groupby("Region").agg(Revenue=("Order_Amount","sum")).sort_values(by="Revenue",ascending=False)
    State_Orders=df.groupby("State").agg(Orders=("Order_ID","nunique"))
    City_Orders=df.groupby("City").agg(Orders=("Order_ID","nunique"))
    Region_Orders=df.groupby("Region").agg(Orders=("Order_ID","nunique"))
    High_Revneue={
        "High_State":State_Revenue["Revenue"].idxmax(),
        "High_State_Revenue":State_Revenue["Revenue"].max(),
        "High_City":City_Revenue["Revenue"].idxmax(),
        "High_City_Revenue":City_Revenue["Revenue"].max(),
        "High_Region":Region_Revenue["Revenue"].idxmax(),
        "High_Region_Revenue":Region_Revenue["Revenue"].max()
    }
    High_Orders={
        "High_State":State_Orders["Orders"].idxmax(),
        "High_State_Orders":State_Orders["Orders"].max(),
        "High_City":City_Orders["Orders"].idxmax(),
        "High_City_Orders":City_Orders["Orders"].max(),
        "High_Region":Region_Orders["Orders"].idxmax(),
        "High_Region_Orders":Region_Orders["Orders"].max()
    }
    Low_Revneue={
            "Low_State":State_Revenue["Revenue"].idxmin(),
            "Low_State_Revenue":State_Revenue["Revenue"].min(),
            "Low_City":City_Revenue["Revenue"].idxmin(),
            "Low_City_Revenue":City_Revenue["Revenue"].min(),
            "Low_Region":Region_Revenue["Revenue"].idxmin(),
            "Low_Region_Revenue":Region_Revenue["Revenue"].min()
        }
    Low_Orders={
            "Low_State":State_Orders["Orders"].idxmin(),
            "Low_State_Orders":State_Orders["Orders"].min(),
            "Low_City":City_Orders["Orders"].idxmin(),
            "Low_City_Orders":City_Orders["Orders"].min(),
            "Low_Region":Region_Orders["Orders"].idxmin(),
            "Low_Region_Orders":Region_Orders["Orders"].min()
        }
    State_Revenue["Revenue_Percentage"] = (State_Revenue["Revenue"] /df["Order_Amount"].sum()) * 100
    City_Revenue["Revenue_Percentage"] = (City_Revenue["Revenue"] / df["Order_Amount"].sum()) * 100
    Region_Revenue["Revenue_Percentage"] = (Region_Revenue["Revenue"] / df["Order_Amount"].sum()) * 100
    State_Revenue["AOV"] = (State_Revenue["Revenue"] / State_Orders["Orders"])
    City_Revenue["AOV"] = (City_Revenue["Revenue"] / City_Orders["Orders"])
    Region_Revenue["AOV"] = (Region_Revenue["Revenue"] / Region_Orders["Orders"])
    return{
        "Overall State Revenue":State_Revenue,
        "Overall City Revenue":City_Revenue,
        "Overall Region Revenue":Region_Revenue,
        "Overall State Orders":State_Orders,
        "Overall City Orders":City_Orders,
        "Overall Region Orders":Region_Orders,
        "Highest Revenue":High_Revneue,
        "Highest Orders":High_Orders,
        "Lowest Revenue":Low_Revneue,
        "Lowest Orders":Low_Orders,
        "State Contribution":State_Revenue["Revenue_Percentage"],
        "City Contribution":City_Revenue["Revenue_Percentage"],
        "Region Contribution":Region_Revenue["Revenue_Percentage"],
        "State AOV":State_Revenue["AOV"],
        "City AOV":City_Revenue["AOV"],
        "Region AOV":Region_Revenue["AOV"]
    }
def product_analysis(df):
    Product_Revenue =df.groupby("Product").agg(Revenue=("Order_Amount", "sum")).sort_values(by="Revenue", ascending=False)
    Product_Quantity=df.groupby("Product").agg(Quantity=("Quantity","sum")).sort_values(by="Quantity",ascending=False)
    Product_Orders=df.groupby("Product").agg(Orders=("Order_ID","nunique")).sort_values(by="Orders",ascending=False)
    Product_Revenue["AOV"] = (Product_Revenue["Revenue"] / Product_Orders["Orders"])
    Category_Revenue =df.groupby("Category").agg(Revenue=("Order_Amount", "sum")).sort_values(by="Revenue", ascending=False)
    Category_Quantity=df.groupby("Category").agg(Quantity=("Quantity","sum")).sort_values(by="Quantity",ascending=False)
    Category_Orders=df.groupby("Category").agg(Orders=("Order_ID","nunique")).sort_values(by="Orders",ascending=False)
    Category_Revenue["AOV"] = (Category_Revenue["Revenue"] / Category_Orders["Orders"])
    Category_Revenue["Revenue_Percentage"] = (Category_Revenue["Revenue"] / df["Order_Amount"].sum()) * 100
    return{
        "Overall_Product_Revenue":Product_Revenue,
        "TOP3_Product_Revenue":Product_Revenue.head(3),
        "Bottom3_Product_Revenue":Product_Revenue.tail(3),
        "Overall_Product_Quantity":Product_Quantity,
        "TOP3_Product_Quantity":Product_Quantity.head(3),
        "Bottom3_Product_Quantity":Product_Quantity.tail(3),
        "Overall_Product_Orders":Product_Orders,
        "TOP3_Product_Orders":Product_Orders.head(3),
        "Bottom3_Product_Orders":Product_Orders.tail(3),
        "Average Product Order Value":Product_Revenue["AOV"],
        "Overall_Category_Revenue":Category_Revenue,
        "TOP3_Category_Revenue":Category_Revenue.head(3),
        "Bottom3_Category_Revenue":Category_Revenue.tail(3),
        "Overall_Category_Quantity":Category_Quantity,
        "TOP3_Category_Quantity":Category_Quantity.head(3),
        "Bottom3_Category_Quantity":Category_Quantity.tail(3),
        "Overall_Category_Orders":Category_Orders,
        "TOP3_Category_Orders":Category_Orders.head(3),
        "Bottom3_Category_Orders":Category_Orders.tail(3),
        "Average Category Order Value":Category_Revenue["AOV"],
        "Category Contribution":Category_Revenue["Revenue_Percentage"]
    }
#*********CUSTOMER ANALYSIS***********
def customer_analysis(df):
    Customer_Revenue = df.groupby("Customer_ID").agg(Customer_Name=("Customer_Name", "first"),Revenue=("Order_Amount", "sum")).sort_values(by="Revenue", ascending=False)
    Customer_Orders = df.groupby("Customer_ID").agg(Orders=("Order_ID", "nunique"))
    Customer_Quantity = df.groupby("Customer_ID").agg(Quantity=("Quantity", "sum"))
    Customer_Data = Customer_Revenue.join(Customer_Orders).join(Customer_Quantity)
    Total_Customers = df["Customer_ID"].nunique()
    Total_Revenue = df["Order_Amount"].sum()
    Customer_Data["AOV"] = (Customer_Data["Revenue"] / Customer_Data["Orders"])
    Repeat_Customers = Customer_Data[Customer_Data["Orders"] > 1]
    Repeat_Customer_Count = len(Repeat_Customers)
    Repeat_Customer_Rate = (Repeat_Customer_Count / Total_Customers) * 100 if Total_Customers else 0
    Top5_Revenue_Customers = Customer_Data.nlargest(5, "Revenue")
    Top5_Order_Customers = Customer_Data.nlargest(5, "Orders")
    Revenue_Per_Customer = (Total_Revenue / Total_Customers if Total_Customers else 0)
    Average_Orders_Per_Customer = (Customer_Data["Orders"].mean())
    return {
        "Total Customers": Total_Customers,
        "Repeat Customer Count": Repeat_Customer_Count,
        "Repeat Customer Rate": Repeat_Customer_Rate,
        "Revenue Per Customer": Revenue_Per_Customer,
        "Average Orders Per Customer": Average_Orders_Per_Customer,
        "Overall Customer Data": Customer_Data,
        "Top 5 Revenue Customers": Top5_Revenue_Customers,
        "Top 5 Order Customers": Top5_Order_Customers,
        "Repeat Customers": Repeat_Customers
    }

#*************ORDER STATUS ANALYSIS*************
def order_status_analysis(df):
    Status_Count = df["Order_Status"].value_counts()
    Total_Orders = df["Order_ID"].nunique()
    Delivered_Orders = df.loc[df["Order_Status"] == "Delivered", "Order_ID"].nunique()
    Cancelled_Orders = df.loc[df["Order_Status"] == "Cancelled", "Order_ID"].nunique()
    Returned_Orders = df.loc[df["Order_Status"] == "Returned", "Order_ID"].nunique()
    Cancellation_Rate = (Cancelled_Orders / Total_Orders * 100 if Total_Orders else 0)
    Delivery_Rate = ((Delivered_Orders + Returned_Orders) / Total_Orders * 100 if Total_Orders else 0)
    Return_Rate = (Returned_Orders / (Delivered_Orders + Returned_Orders) * 100 if (Delivered_Orders + Returned_Orders) else 0)
    return {
        "Order Status Count": Status_Count,
        "Total Orders": Total_Orders,
        "Delivered Orders": Delivered_Orders,
        "Cancelled Orders": Cancelled_Orders,
        "Returned Orders": Returned_Orders,
        "Cancellation Rate": Cancellation_Rate,
        "Delivery Rate": Delivery_Rate,
        "Return Rate": Return_Rate
    }
#*************DELIVERY DURATION ANALYSIS*************
def delivery_duration_analysis(df):
    Delivered_Data = df[df["Order_Status"].isin(["Delivered", "Returned"])].copy()
    Average_Delivery_Days = Delivered_Data["Delivery_Days"].mean()
    Minimum_Delivery_Days = Delivered_Data["Delivery_Days"].min()
    Maximum_Delivery_Days = Delivered_Data["Delivery_Days"].max()
    Delivered_Data["Month"] = Delivered_Data["Order_Date"].dt.month
    Monthly_Delivery = (Delivered_Data.groupby("Month").agg(Average_Delivery_Days=("Delivery_Days", "mean"),Total_Delivered_Orders=("Order_ID", "nunique")).sort_index())
    Delivery_Days_Distribution = (Delivered_Data["Delivery_Days"].value_counts().sort_index())
    Delivered_Data["Calculated_Delivery_Days"] = (Delivered_Data["Delivery_Date"] - Delivered_Data["Order_Date"]).dt.days
    return {
        "Average Delivery Days": Average_Delivery_Days,
        "Minimum Delivery Days": Minimum_Delivery_Days,
        "Maximum Delivery Days": Maximum_Delivery_Days,
        "Monthly Delivery Analysis": Monthly_Delivery,
        "Delivery Days Distribution": Delivery_Days_Distribution,
        "Delivery Date Validation": Delivered_Data[
            [
                "Order_ID",
                "Order_Date",
                "Delivery_Date",
                "Delivery_Days",
                "Calculated_Delivery_Days"
            ]
        ]
    }

#****************Payment Analysis*********************
def payment_analysis(df):
    Payment_Revenue = df.groupby("Payment_Method").agg(Revenue=("Order_Amount", "sum")).sort_values(by="Revenue", ascending=False)
    Payment_Orders = df.groupby("Payment_Method").agg(Orders=("Order_ID", "nunique"))
    Payment_Quantity = df.groupby("Payment_Method").agg(Quantity=("Quantity", "sum"))
    Payment_Data = Payment_Revenue.join(Payment_Orders).join(Payment_Quantity)
    Payment_Data["AOV"] = (Payment_Data["Revenue"] / Payment_Data["Orders"])
    Payment_Data["Revenue_Percentage"] = (Payment_Data["Revenue"] / df["Order_Amount"].sum()) * 100
    Highest_Revenue_Payment = Payment_Data["Revenue"].idxmax()
    Lowest_Revenue_Payment = Payment_Data["Revenue"].idxmin()
    Top3_Payment_Revenue = Payment_Data.nlargest(3, "Revenue")
    Top3_Payment_Orders = Payment_Data.nlargest(3, "Orders")
    return {
        "Overall Payment Data": Payment_Data,
        "Payment Revenue": Payment_Revenue,
        "Payment Orders": Payment_Orders,
        "Payment Quantity": Payment_Quantity,
        "Payment AOV": Payment_Data["AOV"],
        "Payment Contribution": Payment_Data["Revenue_Percentage"],
        "Highest Revenue Payment": Highest_Revenue_Payment,
        "Lowest Revenue Payment": Lowest_Revenue_Payment,
        "Top 3 Payment Revenue": Top3_Payment_Revenue,
        "Top 3 Payment Orders": Top3_Payment_Orders
    }

#***********Discount Analysis*****************
def discount_analysis(df):
    df = df.copy()
    df["Gross_Sales"] = (df["Quantity"] * df["Unit_Price"])
    df["Discount_Amount"] = (df["Gross_Sales"] - df["Order_Amount"])
    Gross_Sales = df["Gross_Sales"].sum()
    Total_Discount = df["Discount_Amount"].sum()
    Net_Sales = df["Order_Amount"].sum()
    Average_Discount_Percentage = (df["Discount_Percent"].mean())
    Discount_Rate = (Total_Discount / Gross_Sales * 100 if Gross_Sales else 0)
    Product_Discount = df.groupby("Product").agg(Total_Discount=("Discount_Amount", "sum"),Average_Discount=("Discount_Percent", "mean"),Gross_Sales=("Gross_Sales", "sum"),Net_Sales=("Order_Amount", "sum")).sort_values(by="Total_Discount", ascending=False)
    Category_Discount = df.groupby("Category").agg(Total_Discount=("Discount_Amount", "sum"),Average_Discount=("Discount_Percent", "mean"),Gross_Sales=("Gross_Sales", "sum"),Net_Sales=("Order_Amount", "sum")).sort_values(by="Total_Discount", ascending=False)
    Discount_Distribution = (df["Discount_Percent"].value_counts().sort_index())
    Highest_Discount_Product = Product_Discount["Total_Discount"].idxmax()
    Highest_Discount_Category = Category_Discount["Total_Discount"].idxmax()
    Top3_Product_Discount = Product_Discount.head(3)
    Top3_Category_Discount = Category_Discount.head(3)
    return {
        "Gross Sales": Gross_Sales,
        "Total Discount": Total_Discount,
        "Net Sales": Net_Sales,
        "Average Discount Percentage": Average_Discount_Percentage,
        "Overall Discount Rate": Discount_Rate,
        "Product Discount Analysis": Product_Discount,
        "Category Discount Analysis": Category_Discount,
        "Discount Distribution": Discount_Distribution,
        "Highest Discount Product": Highest_Discount_Product,
        "Highest Discount Category": Highest_Discount_Category,
        "Top 3 Product Discount": Top3_Product_Discount,
        "Top 3 Category Discount": Top3_Category_Discount
    }































