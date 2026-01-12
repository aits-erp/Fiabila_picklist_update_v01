# picklist_update/overrides/pick_list_validate.py
import frappe

def force_manual_picking(doc, method=None):
    # Disable auto-location logic completely
    doc.pick_manually = 1
