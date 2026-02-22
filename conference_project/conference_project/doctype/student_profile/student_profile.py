# Copyright (c) 2026, ConferenceHub and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
import random
import string


class StudentProfile(Document):
    def before_insert(self):
        if not self.referral_code:
            self.referral_code = self.generate_referral_code()
    
    def generate_referral_code(self):
        """Generate a unique 8-character referral code"""
        while True:
            code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
            if not frappe.db.exists("Student Profile", {"referral_code": code}):
                return code
    
    def add_points(self, points, reason=""):
        """Add points to the student's account"""
        self.points = (self.points or 0) + points
        self.save(ignore_permissions=True)
        
        # Log the points addition (optional - for gamification tracking)
        frappe.log_error(
            message=f"Added {points} points to {self.user}. Reason: {reason}",
            title="Points Added"
        )
