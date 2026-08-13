def safe_filename(value: str) -> str:
    return "".join(
        c if c.isalnum() or c in " _-" else "_" for c in value
    ).strip().replace(" ", "_").lower()
