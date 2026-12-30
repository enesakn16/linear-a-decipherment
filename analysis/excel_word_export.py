"""Optional local XLSX adapter; requires openpyxl. No source data redistributed."""
import sys
from openpyxl import load_workbook
if __name__ == "__main__":
    wb = load_workbook(sys.argv[1], read_only=True)
    for row in list(wb["Kayıtlar"].values)[1:]:
        for word in str(row[4] or "").split(" • "):
            if word.strip():
                print(word.strip())
    wb.close()
