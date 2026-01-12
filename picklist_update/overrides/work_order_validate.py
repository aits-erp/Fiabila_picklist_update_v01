import frappe

def validate_work_order_warehouses(doc, method=None):
    for row in doc.required_items:
        if not row.source_warehouse:
            frappe.throw(
                f"Source Warehouse is mandatory for item {row.item_code}"
            )

        wh = frappe.get_cached_value(
            "Warehouse", row.source_warehouse, "is_group"
        )

        if wh:
            frappe.throw(
                f"Group warehouse is not allowed: {row.source_warehouse}"
            )

        if row.source_warehouse == doc.wip_warehouse:
            frappe.throw(
                f"WIP Warehouse cannot be used as Source Warehouse "
                f"for item {row.item_code}"
            )
