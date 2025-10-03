def format_bill(order_id, table_name, items, total, gst_percentage=18):
    gst_amount = total * gst_percentage / 100
    grand_total = total + gst_amount

    lines = []
    lines.append(f"Order ID: {order_id}")
    lines.append(f"Table: {table_name}")
    lines.append("Items:")
    for name, qty, price in items:
        lines.append(f"  {name} x {qty} @ {price} = {qty*price}")
    lines.append(f"Subtotal: {total:.2f}")
    lines.append(f"GST ({gst_percentage}%): {gst_amount:.2f}")
    lines.append(f"Total: {grand_total:.2f}")
    return "\n".join(lines)
