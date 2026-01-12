import frappe
import erpnext.stock.doctype.pick_list.pick_list as pl


def custom_get_available_item_locations(
    item_code,
    company,
    qty,
    from_warehouses=None,
    ignore_validation=False,
    **kwargs
):
    """
    HARD OVERRIDE:
    - If Pick List is linked to a Work Order, ALWAYS use WO warehouses
    - NEVER fall back to standard logic
    - Prevent JS refresh from injecting WIP
    """

    # 1. Try to get Work Order explicitly
    work_order = kwargs.get("work_order")

    # 2. If not passed, try to infer from Pick List context
    pick_list = kwargs.get("parent")

    if not work_order and pick_list:
        try:
            pl_doc = frappe.get_doc("Pick List", pick_list)
            work_order = pl_doc.work_order
        except Exception:
            pass

    # 3. If still no Work Order, allow standard behavior
    if not work_order:
        return pl._original_get_available_item_locations(
            item_code, company, qty, from_warehouses, ignore_validation
        )

    wo = frappe.get_doc("Work Order", work_order)

    locations = []

    for row in wo.required_items:
        if row.item_code != item_code:
            continue

        # HARD BLOCK WIP — no exceptions
        if row.source_warehouse == wo.wip_warehouse:
            frappe.throw(
                f"WIP Warehouse is not allowed for item {item_code}"
            )

        locations.append({
            "item_code": item_code,
            "warehouse": row.source_warehouse,
            "qty": row.required_qty,
            "stock_qty": row.required_qty
        })

    if not locations:
        frappe.throw(
            f"No source warehouse found in Work Order for item {item_code}"
        )

    return locations


# ---- APPLY PATCH ON IMPORT ----
if not hasattr(pl, "_original_get_available_item_locations"):
    pl._original_get_available_item_locations = pl.get_available_item_locations
    pl.get_available_item_locations = custom_get_available_item_locations
