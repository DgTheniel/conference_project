# Copyright (c) 2024, Conference Project and contributors
# For license information, please see license.txt

import re
from frappe.utils import validate_email_address


def validate_conference_dates(start_date, end_date, deadline=None):
    """Validate that conference dates are logical"""
    errors = []
    
    if start_date and end_date:
        if start_date > end_date:
            errors.append("Start date cannot be after end date")
    
    if deadline and start_date:
        if deadline > start_date:
            errors.append("Submission deadline should be before conference start")
    
    return errors


def validate_url(url, required=False):
    """Validate URL format"""
    if not url:
        return None if not required else "URL is required"
    
    url_pattern = re.compile(
        r'^https?://'  # http:// or https://
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'  # domain
        r'localhost|'  # localhost
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # or ip
        r'(?::\d+)?'  # optional port
        r'(?:/?|[/?]\S+)$', re.IGNORECASE)
    
    if not url_pattern.match(url):
        return "Invalid URL format"
    
    return None


def validate_slug(slug, doctype, current_name=None):
    """Check if slug is unique for the given doctype"""
    import frappe
    
    filters = {"slug": slug}
    if current_name:
        filters["name"] = ["!=", current_name]
    
    if frappe.db.exists(doctype, filters):
        return f"Slug '{slug}' already exists"
    
    return None


def validate_academic_level(level):
    """Validate academic level"""
    valid_levels = [
        "Undergraduate",
        "Masters",
        "PhD",
        "Postdoc",
        "Faculty",
        "Industry Professional",
        "All Levels"
    ]
    
    if level and level not in valid_levels:
        return f"Invalid academic level. Must be one of: {', '.join(valid_levels)}"
    
    return None


def validate_referral_code(code):
    """Validate referral code format"""
    if not code:
        return None
    
    if len(code) != 8:
        return "Referral code must be 8 characters"
    
    if not code.isalnum():
        return "Referral code must be alphanumeric"
    
    return None
