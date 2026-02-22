# Copyright (c) 2026, ConferenceHub and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class SavedConference(Document):
    def after_insert(self):
        # Increment save count on the conference
        conference = frappe.get_doc("Conference", self.conference)
        conference.increment_save_count(1)
    
    def on_trash(self):
        # Decrement save count on the conference
        conference = frappe.get_doc("Conference", self.conference)
        conference.increment_save_count(-1)
