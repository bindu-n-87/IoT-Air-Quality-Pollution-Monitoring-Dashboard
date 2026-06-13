import os
import pandas as pd

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak
)

from reportlab.lib.styles import getSampleStyleSheet


CSV_FILE = "data/air_quality_logs.csv"
REPORT_DIR = "reports"

os.makedirs(REPORT_DIR, exist_ok=True)


def generate_txt_report(df):

    txt_file = os.path.join(
        REPORT_DIR,
        "air_quality_report.txt"
    )

    with open(txt_file, "w") as file:

        file.write("AIR QUALITY MONITORING REPORT\n")
        file.write("=" * 50 + "\n\n")

        file.write(df.to_string())

    print("TXT report generated.")


def generate_summary_csv(df):

    summary = {
        "Total Readings": [len(df)],
        "Average AQI": [round(df["AQI"].mean(), 2)],
        "Maximum AQI": [df["AQI"].max()],
        "Minimum AQI": [df["AQI"].min()],
        "Average Temperature": [
            round(df["Temperature"].mean(), 2)
        ],
        "Average Humidity": [
            round(df["Humidity"].mean(), 2)
        ]
    }

    summary_df = pd.DataFrame(summary)

    summary_df.to_csv(
        os.path.join(
            REPORT_DIR,
            "air_quality_summary.csv"
        ),
        index=False
    )

    print("Summary CSV generated.")


def generate_pdf_report(df):

    pdf_path = os.path.join(
        REPORT_DIR,
        "air_quality_report.pdf"
    )

    doc = SimpleDocTemplate(pdf_path)

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "Air Quality Monitoring Report",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph(
            f"Total Readings: {len(df)}",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"Average AQI: {round(df['AQI'].mean(),2)}",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"Maximum AQI: {df['AQI'].max()}",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"Minimum AQI: {df['AQI'].min()}",
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 20))

    content.append(
        Paragraph(
            "Environmental Data Summary",
            styles["Heading2"]
        )
    )

    content.append(
        Paragraph(
            df.tail(20).to_string(),
            styles["Code"]
        )
    )

    doc.build(content)

    print("PDF report generated.")


def main():

    if not os.path.exists(CSV_FILE):
        print("Log file not found.")
        return

    df = pd.read_csv(CSV_FILE)

    generate_txt_report(df)
    generate_summary_csv(df)
    generate_pdf_report(df)

    print("\nAll reports generated successfully.")


if __name__ == "__main__":
    main()