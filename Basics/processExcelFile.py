# Process Excel File in Python using openpyxl
# The openpyxl library allows you to read and write Excel files in Python.
from openpyxl import load_workbook

# Load the workbook
workbook = load_workbook("example.xlsx")

# Select the active sheet
sheet = workbook.active

def read_excel_file(sheet):
    # Iterate through the rows and columns of the sheet
    for row in sheet.iter_rows(values_only=True):
        print(row)

# Call the function to read the Excel file
read_excel_file(sheet)
