# Copyright (c) 2026, ConferenceHub and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class CuratedLink(Document):
    def increment_click_count(self):
        """Increment the click count when user clicks to visit external link"""
        frappe.db.set_value(
            "Curated Link",
            self.name,
            "click_count",
            (self.click_count or 0) + 1,
            update_modified=False
        )
    
    def increment_save_count(self, delta=1):
        """Increment or decrement the save count"""
        frappe.db.set_value(
            "Curated Link",
            self.name,
            "save_count",
            max(0, (self.save_count or 0) + delta),
            update_modified=False
        )
