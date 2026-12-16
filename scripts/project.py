def number(value, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError(f"expected integer of at least {minimum}")
    return value


def run(job, base):
    """Normalize quoted totals against a common scope."""
    currency = job["currency"]
    if not isinstance(currency, str) or not currency.strip():
        raise ValueError("a currency label is required")
    if not isinstance(job["required"], dict):
        raise ValueError("required quantities must be an object")
    required = {key: number(value, 1) for key, value in job["required"].items()}
    if not required or not isinstance(job["quotes"], list) or not job["quotes"]:
        raise ValueError("supply required quantities and at least one quote")
    rows = []
    seen = set()
    for quote in job["quotes"]:
        vendor = quote["vendor"]
        if not isinstance(vendor, str) or not vendor.strip() or vendor in seen:
            raise ValueError("vendor names must be nonempty and unique")
        seen.add(vendor)
        if quote["currency"] != currency:
            raise ValueError(f"{vendor} uses a currency different from the comparison")
        included = {}
        total = number(quote["fees_minor"])
        if not isinstance(quote["items"], list):
            raise ValueError("items must be a list")
        for item in quote["items"]:
            key = item["id"]
            if not isinstance(key, str) or not key.strip():
                raise ValueError("deliverable IDs must be nonempty strings")
            quantity = number(item["quantity"], 1)
            included[key] = included.get(key, 0) + quantity
            total += quantity * number(item["unit_minor"])
        missing = {key: quantity - included.get(key, 0) for key, quantity in required.items()
                   if included.get(key, 0) < quantity}
        rows.append({"vendor": vendor, "total_minor": total, "missing": missing})
    ranked = sorted((row for row in rows if not row["missing"]),
                    key=lambda row: (row["total_minor"], row["vendor"]))
    return {"currency": currency, "quotes": rows, "ranked_complete": [row["vendor"] for row in ranked]}
