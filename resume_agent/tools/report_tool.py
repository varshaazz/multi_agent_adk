def generate_markdown_report(content: str) -> str:
    """
    Generates a markdown formatted report.
    """
    report = f"# Resume Analysis Report\n\n{content}"
    
    with open("report.md", "w") as f:
        f.write(report)

    return "Report generated: report.md"