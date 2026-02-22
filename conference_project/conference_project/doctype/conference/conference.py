# Copyright (c) 2026, ConferenceHub and contributors
# For license information, please see license.txt

import re
import frappe
from frappe.model.document import Document


def make_slug(text):
    """Generate URL-friendly slug from text"""
    if not text:
        return ""
    slug = text.lower()
    slug = re.sub(r'[^a-z0-9]+', '-', slug)
    slug = slug.strip('-')
    return re.sub(r'-+', '-', slug)


class Conference(Document):
    def before_save(self):
        # Auto-generate slug from title if not provided
        if not self.slug:
            self.slug = self.generate_unique_slug()
    
    def generate_unique_slug(self):
        """Generate a unique slug from the title"""
        base_slug = make_slug(self.title)
        slug = base_slug
        counter = 1
        
        while frappe.db.exists("Conference", {"slug": slug, "name": ("!=", self.name or "")}):
            slug = f"{base_slug}-{counter}"
            counter += 1
        
        return slug
    
    def increment_view_count(self):
        """Increment the view count"""
        frappe.db.set_value(
            "Conference",
            self.name,
            "view_count",
            (self.view_count or 0) + 1,
            update_modified=False
        )
    
    def increment_save_count(self, delta=1):
        """Increment or decrement the save count"""
        frappe.db.set_value(
            "Conference",
            self.name,
            "save_count",
            max(0, (self.save_count or 0) + delta),
            update_modified=False
        )
    
    def increment_share_count(self):
        """Increment the share count"""
        frappe.db.set_value(
            "Conference",
            self.name,
            "share_count",
            (self.share_count or 0) + 1,
            update_modified=False
        )
