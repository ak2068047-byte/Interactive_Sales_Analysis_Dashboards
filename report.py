# from reportlab.platypus import SimpleDocTemplate, Image, Paragraph, Spacer
# from reportlab.lib.styles import getSampleStyleSheet

# doc = SimpleDocTemplate('report.pdf')
# styles = getSampleStyleSheet()

# elements = []

# elements.append(Paragraph('Sales Analysis Report', styles=['Title']))
# elements.append(Spacer(1, 20))

# elements.append(Image("Bar_plot.png", width=400, height=250))
# elements.append(Paragraph("""Top category/region generates highest revenue.
# Business should focus more on this segment.""", styles['Normal']))
# elements.append(Spacer(1, 20))

# elements.append(Image("Box_plot.png", width=400, height=250))
# elements.append(Paragraph("""Sales distribution shows variability and outliers.
# Some extreme values may need investigation.""", styles['Normal']))
# elements.append(Spacer(1, 20))

# elements.append(Image("Pie_plot.png", width=400, height=250))
# elements.append(Paragraph("""Displays proportion of categories.
# Highlights dominant segment.""", styles['Normal']))
# elements.append(Spacer(1, 20))

# elements.append(Image("Count_plot.png", width=400, height=250))
# elements.append(Paragraph("""Shows frequency of categories.
# Indicates which category appears most often.""", styles['Normal']))
# elements.append(Spacer(1, 20))

# elements.append(Image("Pie_chart.png", width=400, height=250))
# elements.append(Paragraph("""Majority share belongs to one category.
# Business depends heavily on this segment.""", styles['Normal']))
# elements.append(Spacer(1, 20))

# elements.append(Image("Scatter_plot.png", width=400, height=250))
# elements.append(Paragraph("""Shows relationship between variables.
# Helps detect trends or patterns.""", styles['Normal']))
# elements.append(Spacer(1, 20))

# elements.append(Image("Subplots.png", width=400, height=250))
# elements.append(Paragraph("""Multiple visualizations provide combined insights.
# Helps compare different aspects together.""", styles['Normal']))
# elements.append(Spacer(1, 20))

# elements.append(Image("Line_plot.png", width=400, height=250))
# elements.append(Paragraph("""The line plot shows the trend of sales over time.
# It helps identify patterns such as growth, decline, or fluctuations.""", styles['Normal']))
# elements.append(Spacer(1, 20))

# elements.append(Image("Histogram.png", width=400, height=250))
# elements.append(Paragraph("""Sales distribution is [normal/skewed].
# Most transactions fall in a specific range.""", styles['Normal']))
# elements.append(Spacer(1, 20))

# elements.append(Image("Cat_plot.png", width=400, height=250))
# elements.append(Paragraph("""Comparison across categories highlights performance differences.
# Helps identify strong vs weak segments.""", styles['Normal']))
# elements.append(Spacer(1, 20))

# doc.build(elements)



from reportlab.platypus import SimpleDocTemplate, Image, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

# Create PDF
doc = SimpleDocTemplate("sales_report.pdf")
styles = getSampleStyleSheet()

elements = []

# 🔥 Title
elements.append(Paragraph("Sales Analysis Report", styles['Title']))
elements.append(Spacer(1, 10))
elements.append(Paragraph("Prepared by: Abhishek Kumar", styles['Normal']))
elements.append(Spacer(1, 20))


# 🟢 Function to add plot + insight (to avoid repetition)
def add_section(title, image_path, insight):
    elements.append(Paragraph(title, styles['Heading2']))
    
    img = Image(image_path, width=400, height=250)
    img.hAlign = 'CENTER'
    elements.append(img)
    
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph(insight, styles['Normal']))
    elements.append(Spacer(1, 20))


# 🔥 Add All Plots

add_section(
    "Bar Plot - Sales by Category",
    "Bar_plot.png",
    "Top category/region generates highest revenue. Business should focus more on this segment."
)

add_section(
    "Box Plot - Sales Distribution",
    "Box_plot.png",
    "Sales distribution shows variability and outliers. Some extreme values may need investigation."
)

add_section(
    "Pie Plot - Category Share",
    "Pie_plot.png",
    "Displays proportion of categories. Highlights dominant segment."
)

add_section(
    "Count Plot - Frequency Analysis",
    "Count_plot.png",
    "Shows frequency of categories. Indicates which category appears most often."
)

add_section(
    "Pie Chart - Contribution",
    "Pie_chart.png",
    "Majority share belongs to one category. Business depends heavily on this segment."
)

add_section(
    "Scatter Plot - Relationship",
    "Scatter_plot.png",
    "Shows relationship between variables. Helps detect trends or patterns."
)

add_section(
    "Subplots - Combined Analysis",
    "Subplots.png",
    "Multiple visualizations provide combined insights. Helps compare different aspects together."
)

add_section(
    "Line Plot - Sales Trend",
    "Line_plot.png",
    "The line plot shows the trend of sales over time. It helps identify patterns such as growth, decline, or fluctuations."
)

add_section(
    "Histogram - Sales Distribution",
    "Histogram.png",
    "Sales distribution is skewed or normal. Most transactions fall in a specific range."
)

add_section(
    "Cat Plot - Category Comparison",
    "Cat_plot.png",
    "Comparison across categories highlights performance differences. Helps identify strong vs weak segments."
)


# 🔥 Build PDF
doc.build(elements)

print("✅ PDF Generated Successfully: sales_report.pdf")