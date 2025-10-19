from typing import Any, Callable
from functools import wraps

type Data = dict[str, Any]
type ExportFn = Callable[[Data], None]

export_functions: dict[str, ExportFn] = {}

def register_exporter(format: str) -> Callable[[ExportFn], ExportFn]:
    def decorator(fn: ExportFn) -> ExportFn:
        @wraps(fn)
        def wrapper(data: Data) -> None:
            return fn(data)
        
        export_functions[format] = wrapper
        return wrapper
    return decorator


@register_exporter("pdf")
def export_pdf(data: Data) -> None:
    print(f"Exporting data to PDF: {data}")

@register_exporter("csv")
def export_csv(data: Data) -> None:
    print(f"Exporting data to CSV: {data}")

@register_exporter("excel")
def export_excel(data: Data) -> None:
    print(f"Exporting data to Excel: {data}")

@register_exporter("json")
def export_json(data: Data) -> None:
    print(f"Exporting data to JSON: {data}")



def export_data(data: Data, format: str) -> None:
    export = export_functions.get(format)
    if export is None:
        raise ValueError(f"Invalid format: {format}")
    export(data)

def main() -> None:
    sample_data: Data = {"name": "John", "age": 30}
    
    export_data(sample_data, "pdf")
    export_data(sample_data, "csv")
    export_data(sample_data, "excel")
    export_data(sample_data, "json")


if __name__ == "__main__":
    main()
