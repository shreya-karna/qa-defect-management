from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
WORKBOOKS = [
    "Bug_Reports/Bug_Log.xlsx",
    "Metrics/Defect_Metrics.xlsx",
    "Risk_Management/Severity_Priority_Matrix.xlsx",
]


def main():
    for relative_path in WORKBOOKS:
        path = ROOT / relative_path
        if not path.is_file():
            raise SystemExit(f"Missing workbook: {relative_path}")
        workbook = load_workbook(path, read_only=True, data_only=False)
        if not workbook.sheetnames:
            raise SystemExit(f"No worksheets found: {relative_path}")
        if not any(sheet.max_row for sheet in workbook.worksheets):
            raise SystemExit(f"Workbook has no populated rows: {relative_path}")
        print(f"OK: {relative_path} ({', '.join(workbook.sheetnames)})")
        workbook.close()


if __name__ == "__main__":
    main()
