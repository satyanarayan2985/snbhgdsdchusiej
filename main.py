from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 14)
        self.cell(0, 10, 'Data Mining and Data Warehousing (DMDW) - Complete Notes', ln=True, align='C')
        self.ln(5)

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, title, ln=True, align='L')
        self.ln(2)

    def chapter_body(self, body):
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 8, body)
        self.ln()

    def add_chapter(self, title, body):
        self.add_page()
        self.chapter_title(title)
        self.chapter_body(body)

pdf = PDF()
pdf.set_auto_page_break(auto=True, margin=15)

content = {
    "1. Introduction to DMDW": """
- Data Warehousing: A centralized repository to store integrated, historical, and subject-oriented data.
- Data Mining: Process of extracting useful patterns and knowledge from large data sets.
- Importance: Supports decision-making, business intelligence, and predictive analytics.
""",
    "2. Data Warehouse Concepts": """
- Characteristics: Subject-Oriented, Integrated, Non-Volatile, Time-Variant.
- Architectures: Single-tier, Two-tier, Three-tier.
- Components: ETL (Extract, Transform, Load), Data Marts, Metadata, OLAP.
- Schemas: Star Schema, Snowflake Schema, Galaxy Schema.
""",
    "3. ETL Process": """
- Extract: Pulling data from multiple sources.
- Transform: Data cleaning, normalization, transformation.
- Load: Inserting data into the data warehouse.
""",
    "4. OLAP (Online Analytical Processing)": """
- Types: ROLAP, MOLAP, HOLAP.
- Operations: Roll-up, Drill-down, Slice, Dice, Pivot.
- OLAP Cubes: Multi-dimensional representation of data.
""",
    "5. Data Mining Techniques": """
- Classification: Decision Trees, Naive Bayes, SVM.
- Clustering: K-Means, Hierarchical Clustering.
- Regression: Linear, Logistic.
- Association Rules: Apriori, FP-Growth.
- Anomaly Detection: Outlier analysis, Isolation Forest.
""",
    "6. Data Mining Process (CRISP-DM)": """
- Business Understanding
- Data Understanding
- Data Preparation
- Modeling
- Evaluation
- Deployment
""",
    "7. Evaluation & Validation": """
- Metrics for Classification: Accuracy, Precision, Recall, F1-Score.
- Metrics for Clustering: Silhouette Score, Davies–Bouldin Index.
- Cross-validation and model tuning.
""",
    "8. Applications of DMDW": """
- Market Basket Analysis
- Fraud Detection
- Customer Segmentation
- Healthcare Analytics
- Recommendation Systems
""",
    "9. Tools & Technologies": """
- Data Warehousing: Snowflake, Amazon Redshift, Google BigQuery.
- Data Mining: Weka, RapidMiner, Python (scikit-learn, pandas), R.
- Big Data: Apache Spark, Hadoop.
"""
}

for title, body in content.items():
    pdf.add_chapter(title, body)

pdf.output("DMDW_Complete_Notes.pdf")
