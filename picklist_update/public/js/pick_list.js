frappe.ui.form.on("Pick List", {
    onload(frm) {
        // Force manual picking mode
        frm.set_value("pick_manually", 1);
    },

    refresh(frm) {
        // Remove auto-fetch behaviour
        if (frm.page && frm.page.clear_inner_toolbar) {
            frm.page.clear_inner_toolbar();
        }
    }
});
