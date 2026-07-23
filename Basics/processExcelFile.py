# Process Excel File in Python using openpyxl
# The openpyxl library allows you to read and write Excel files in Python.
from openpyxl import load_workbook

# Load the workbook
workbook = load_workbook("example.xlsx")

# Select the active sheet
sheet = workbook.active

# Other available methods to select a sheet:
# sheet = workbook['Sheet1']  # Select a sheet by name
# sheet = workbook.get_sheet_by_name('Sheet1')  # Another way to select a sheet by name

# Get the value of a specific cell
cell_value = sheet['A1'].value
print(f"Value of cell A1: {cell_value}")

def read_excel_file(sheet):
    # Iterate through the rows and columns of the sheet
    for row in sheet.iter_rows(values_only=True):
        print(row)

# Call the function to read the Excel file
read_excel_file(sheet)
