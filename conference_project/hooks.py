app_name = "conference_project"
app_title = "ConferenceHub - Student Conference Discovery"
app_publisher = "ConferenceHub"
app_description = "A platform for students worldwide to discover conferences, fellowships, grants and funded opportunities"
app_email = "contact@conferencehub.app"
app_license = "mit"

# Required Apps
required_apps = []

# Includes in <head>
# ------------------
# include js, css files in header of desk.html
# app_include_css = "/assets/conference_project/css/conference_project.css"
# app_include_js = "/assets/conference_project/js/conference_project.js"

# include js, css files in header of web template
# web_include_css = "/assets/conference_project/css/conference_project.css"
# web_include_js = "/assets/conference_project/js/conference_project.js"

# include custom scss in every website theme (without signing in)
# website_theme_scss = "conference_project/public/scss/website"

# include js in page
# page_js = {"page" : "public/js/file.js"}

# Fixtures
# --------
fixtures = [
    {
        "dt": "Field Of Study",
        "filters": [["is_active", "=", 1]]
    }
]

# Document Events
# ---------------
# Disabled for now - add when implementing these handlers
# doc_events = {
#     "Conference": {
#         "before_save": "conference_project.utils.validators.validate_conference",
#         "after_insert": "conference_project.utils.helpers.on_conference_created"
#     },
#     "Curated Link": {
#         "after_insert": "conference_project.utils.helpers.on_curated_link_created"
#     }
# }

# Scheduled Tasks
# ---------------
# Disabled for now - add when implementing task handlers
# scheduler_events = {
#     "daily": [
#         "conference_project.tasks.archive_expired_conferences",
#         "conference_project.tasks.send_deadline_reminders"
#     ],
#     "hourly": [
#         "conference_project.tasks.run_scheduled_scrapers"
#     ]
# }

# Website Route Rules
# ------------------
website_route_rules = [
    {"from_route": "/conferences", "to_route": "Conference"},
    {"from_route": "/conferences/<path:slug>", "to_route": "Conference"},
]

# API Whitelist
# -------------
# Methods that can be called without authentication
guest_methods = [
    "conference_project.api.v1.conferences.get_conferences",
    "conference_project.api.v1.conferences.get_conference_by_slug",
    "conference_project.api.v1.conferences.get_featured",
    "conference_project.api.v1.conferences.get_closing_soon",
    "conference_project.api.v1.search.search_conferences",
    "conference_project.api.v1.search.get_suggestions",
    "conference_project.api.v1.fields.get_fields",
    "conference_project.api.v1.links.get_curated_links",
    "conference_project.api.v1.links.track_click",
]

# Jinja
# -----
# Add methods and filters to jinja environment
# jinja = {
#     "methods": "conference_project.utils.jinja_methods",
#     "filters": "conference_project.utils.jinja_filters"
# }

# Installation
# ------------
# before_install = "conference_project.install.before_install"
# after_install = "conference_project.install_setup.after_install"

# Desk Notifications
# ------------------
# notification_config = "conference_project.notifications.get_notification_config"

# User Data Protection
# --------------------
user_data_fields = [
    {
        "doctype": "Student Profile",
        "filter_by": "user",
        "redact_fields": ["university_email", "bio"],
        "partial": 1,
    },
    {
        "doctype": "Saved Conference",
        "filter_by": "user",
        "strict": False,
    },
]

# Authentication and authorization
# --------------------------------
# auth_hooks = [
#     "conference_project.auth.validate"
# ]
