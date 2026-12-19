import csv
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

# File paths
csv_file = Path("database/contact_submissions.csv")
excel_file = Path("database/contact_submissions.xlsx")

# Check whether CSV exists
if not csv_file.exists():
    print("No contact submissions found.")
    raise SystemExit

# Create Excel workbook
workbook = Workbook()
sheet = workbook.active
sheet.title = "Contact Submissions"

# Read CSV and transfer data to Excel
with open(csv_file, "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)

    for row in reader:
        sheet.append(row)

# Format header
for cell in sheet[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill(
        start_color="17365D",
        end_color="17365D",
        fill_type="solid"
    )
    cell.alignment = Alignment(horizontal="center")

# Adjust column widths
for column in sheet.columns:
    max_length = max(
        len(str(cell.value or "")) for cell in column
    )
    sheet.column_dimensions[column[0].column_letter].width = min(
        max_length + 4, 50
    )

# Freeze header row
sheet.freeze_panes = "A2"

# Save Excel file
workbook.save(excel_file)

print(f"Excel file created successfully: {excel_file}")
