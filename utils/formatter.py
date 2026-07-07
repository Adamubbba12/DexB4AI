def format_number(value):

    if value is None:
        return "N/A"

    try:
        value = float(value)
    except:
        return str(value)

    if value >= 1_000_000_000:
        return f"${value/1_000_000_000:.2f}B"

    if value >= 1_000_000:
        return f"${value/1_000_000:.2f}M"

    if value >= 1_000:
        return f"${value/1_000:.2f}K"

    return f"${value:.2f}"
