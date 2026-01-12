# picklist_update/overrides/work_order_make_pick_list.py
import frappe
from frappe.model.mapper import get_mapped_doc

@frappe.whitelist()
def make_pick_list(work_order):
    def postprocess(source, target):
        target.locations = []

        for row in source.required_items:
            target.append("locations", {
                "item_code": row.item_code,
                "item_name": row.item_name,
                "qty": row.required_qty,
                "stock_qty": row.required_qty,
                "uom": row.stock_uom,
                "conversion_factor": 1,
                "source_warehouse": row.source_warehouse
            })

        target.pick_manually = 1  # CRITICAL

    return get_mapped_doc(
        "Work Order",
        work_order,
        {"Work Order": {"doctype": "Pick List"}},
        postprocess
    )
