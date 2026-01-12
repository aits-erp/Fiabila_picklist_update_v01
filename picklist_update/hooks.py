app_name = "picklist_update"
app_title = "Picklist Update"
app_publisher = "aits"
app_description = "fiabilas picklist update"
app_email = "nikhil@aitsind.com"
app_license = "mit"

fixtures = [
    {
        "dt": "Custom Field",
        "filters": [
            ["module", "=", "Picklist Update"],
        ]
    }
]

override_whitelisted_methods = {
    "erpnext.stock.doctype.pick_list.pick_list.get_available_item_locations":
        "picklist_update.overrides.pick_list_filter.get_available_item_locations"
}

# doc_events = {
#     "Work Order": {
#         "validate": "picklist_update.overrides.work_order_validate.validate_work_order_warehouses"
#     },
#     "Pick List": {
#         "before_insert": "picklist_update.overrides.pick_list_validate.force_manual_picking"
#     }
# }

# override_whitelisted_methods = {
#     "erpnext.manufacturing.doctype.work_order.work_order.make_pick_list":
#         "picklist_update.overrides.work_order_make_pick_list.make_pick_list"
# }

# doctype_js = {
#     "Pick List": "public/js/pick_list.js"
# }

# def boot_session(bootinfo):
#     import erpnext.stock.doctype.pick_list.pick_list as pl
#     from picklist_update.overrides.pick_list_locations_override import (
#         get_available_item_locations
#     )

#     pl.get_available_item_locations = get_available_item_locations

# def before_request():
#     """
#     Ensures monkey patch is applied for every worker
#     before any Pick List logic runs.
#     """
#     import erpnext.stock.doctype.pick_list.pick_list as pl
#     from picklist_update.monkey_patches import custom_get_available_item_locations

#     if not hasattr(pl, "_original_get_available_item_locations"):
#         pl._original_get_available_item_locations = pl.get_available_item_locations
#         pl.get_available_item_locations = custom_get_available_item_locations


# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "picklist_update",
# 		"logo": "/assets/picklist_update/logo.png",
# 		"title": "Picklist Update",
# 		"route": "/picklist_update",
# 		"has_permission": "picklist_update.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/picklist_update/css/picklist_update.css"
# app_include_js = "/assets/picklist_update/js/picklist_update.js"

# include js, css files in header of web template
# web_include_css = "/assets/picklist_update/css/picklist_update.css"
# web_include_js = "/assets/picklist_update/js/picklist_update.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "picklist_update/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "picklist_update/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "picklist_update.utils.jinja_methods",
# 	"filters": "picklist_update.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "picklist_update.install.before_install"
# after_install = "picklist_update.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "picklist_update.uninstall.before_uninstall"
# after_uninstall = "picklist_update.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "picklist_update.utils.before_app_install"
# after_app_install = "picklist_update.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "picklist_update.utils.before_app_uninstall"
# after_app_uninstall = "picklist_update.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "picklist_update.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"picklist_update.tasks.all"
# 	],
# 	"daily": [
# 		"picklist_update.tasks.daily"
# 	],
# 	"hourly": [
# 		"picklist_update.tasks.hourly"
# 	],
# 	"weekly": [
# 		"picklist_update.tasks.weekly"
# 	],
# 	"monthly": [
# 		"picklist_update.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "picklist_update.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "picklist_update.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "picklist_update.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["picklist_update.utils.before_request"]
# after_request = ["picklist_update.utils.after_request"]

# Job Events
# ----------
# before_job = ["picklist_update.utils.before_job"]
# after_job = ["picklist_update.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"picklist_update.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

