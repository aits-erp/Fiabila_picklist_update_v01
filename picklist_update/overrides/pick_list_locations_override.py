import frappe

def get_available_item_locations(
    item_code,
    company,
    qty,
    from_warehouses=None,
    ignore_validation=False,
    **kwargs
):
    work_order = kwargs.get("work_order")

    # If not from Work Order, do NOT interfere
    if not work_order:
        from erpnext.stock.doctype.pick_list.pick_list import (
            get_available_item_locations as standard
        )
        return standard(
            item_code, company, qty, from_warehouses, ignore_validation
        )

    wo = frappe.get_doc("Work Order", work_order)

    locations = []

    for row in wo.required_items:
        if row.item_code != item_code:
            continue

        locations.append({
            "item_code": item_code,
            "warehouse": row.source_warehouse,
            "qty": row.required_qty,
            "stock_qty": row.required_qty
        })

    if not locations:
        frappe.throw(
            f"No source warehouse defined in Work Order "
            f"for item {item_code}"
        )

    return locations
