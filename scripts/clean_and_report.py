
import pandas as pd
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors

# Load raw dataset
df = pd.read_csv("data/raw_sales_data.csv")

# Data cleaning
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["Region"] = df["Region"].str.strip().str.title()
df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
df.dropna(inplace=True)

# Save cleaned dataset
df.to_csv("data/clean_sales_data.csv", index=False)

# Summary
summary_region = df.groupby("Region")["Sales"].sum()
summary_product = df.groupby("Product")["Sales"].sum()

# Charts
plt.figure(figsize=(5,4))
summary_region.plot(kind="bar")
plt.title("Total Sales by Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("reports/sales_by_region.png")
plt.close()

plt.figure(figsize=(5,4))
summary_product.plot(kind="bar", color="skyblue")
plt.title("Total Sales by Product")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("reports/sales_by_product.png")
plt.close()

# PDF Report
doc = SimpleDocTemplate("reports/sales_report.pdf")
styles = getSampleStyleSheet()
story = []

story.append(Paragraph("Sales Report", styles["Title"]))
story.append(Spacer(1, 12))
story.append(Paragraph("Overview", styles["Heading2"]))
story.append(Paragraph(f"Total Sales: ${df['Sales'].sum():,.2f}", styles["Normal"]))

story.append(Spacer(1, 12))
story.append(Paragraph("Sales by Region", styles["Heading2"]))
story.append(Image("reports/sales_by_region.png", width=300, height=200))

story.append(Spacer(1, 12))
story.append(Paragraph("Sales by Product", styles["Heading2"]))
story.append(Image("reports/sales_by_product.png", width=300, height=200))

table_data = [["Region", "Total Sales"]] + summary_region.reset_index().values.tolist()
table = Table(table_data)
table.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.lightgrey),
                           ("GRID", (0,0), (-1,-1), 1, colors.black)]))
story.append(Paragraph("Summary Table", styles["Heading2"]))
story.append(table)

doc.build(story)

print("Data cleaned and report generated successfully!")
