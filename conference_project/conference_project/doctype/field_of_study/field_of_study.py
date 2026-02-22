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


class FieldOfStudy(Document):
    def before_save(self):
        if not self.slug:
            self.slug = make_slug(self.field_name)
