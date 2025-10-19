from typing import Any

type Data = dict[str, Any]

def export_pdf(data: Data) -> None:
    print(f"Exporting data to PDF: {data}")

def export_csv(data: Data) -> None:
    print(f"Exporting data to CSV: {data}")

def export_excel(data: Data) -> None:
    print(f"Exporting data to Excel: {data}")

def export_json(data: Data) -> None:
    print(f"Exporting data to JSON: {data}")




def export_data(data: Data, format: str) -> None:
    if format == "pdf":
        export_pdf(data)
    elif format == "csv":
        export_csv(data)
    elif format == "excel":
        export_excel(data)
    elif format == "json":
        export_json(data)
    else:
        raise ValueError(f"Invalid format: {format}")

def main() -> None:
    sample_data: Data = {"name": "John", "age": 30}
    
    export_data(sample_data, "pdf")
    export_data(sample_data, "csv")
    export_data(sample_data, "excel")
    export_data(sample_data, "json")


if __name__ == "__main__":
    main()
