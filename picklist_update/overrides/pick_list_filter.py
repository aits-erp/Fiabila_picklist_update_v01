import frappe
from erpnext.stock.doctype.pick_list.pick_list import (
    get_available_item_locations as standard_get_locations
)

def get_available_item_locations(
    item_code,
    from_warehouses,
    required_qty,
    company,
    ignore_validation=False,
    picked_item_details=None,
    consider_rejected_warehouses=False,
):
    """
    Filter Pick List warehouses using
    Warehouse.custom_consider_for_picklist = 1
    """

    # 1. Call standard ERPNext logic
    locations = standard_get_locations(
        item_code,
        from_warehouses,
        required_qty,
        company,
        ignore_validation,
        picked_item_details,
        consider_rejected_warehouses,
    )

    if not locations:
        return locations

    # 2. Fetch warehouses explicitly allowed for Pick List
    allowed_warehouses = set(
        frappe.get_all(
            "Warehouse",
            filters={"custom_consider_for_picklist": 1},
            pluck="name",
        )
    )

    # 3. Filter out everything else (WIP, random, fallback)
    filtered_locations = [
        loc for loc in locations
        if loc.get("warehouse") in allowed_warehouses
    ]

    # 4. If ERPNext tried to use only disallowed warehouses → fail
    if not filtered_locations:
        frappe.throw(
            f"No Pick List–allowed warehouse found for item {item_code}. "
            f"Please check Warehouse → Consider for Pick List."
        )

    return filtered_locations
