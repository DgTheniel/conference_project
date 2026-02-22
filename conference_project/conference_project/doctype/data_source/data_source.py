# Copyright (c) 2024, Conference Project and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import now_datetime


class DataSource(Document):
    def update_fetch_status(self, status, items_count=0, error=None):
        """Update the fetch status after a scrape/API call"""
        self.last_fetched = now_datetime()
        self.last_status = status
        
        if items_count > 0:
            self.total_items_fetched = (self.total_items_fetched or 0) + items_count
        
        if error:
            self.last_error = str(error)[:500]  # Truncate to 500 chars
        else:
            self.last_error = None
        
        self.save(ignore_permissions=True)
    
    def should_fetch(self):
        """Check if this source should be fetched based on frequency"""
        if not self.is_active:
            return False
        
        if not self.last_fetched:
            return True
        
        from frappe.utils import time_diff_in_hours
        hours_since_fetch = time_diff_in_hours(now_datetime(), self.last_fetched)
        return hours_since_fetch >= (self.fetch_frequency_hours or 24)
