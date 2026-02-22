# Copyright (c) 2024, Conference Project and contributors
# For license information, please see license.txt

import re
import frappe
from frappe.utils import now_datetime, getdate, add_days


def generate_slug(text):
    """Generate URL-friendly slug from text"""
    if not text:
        return ""
    
    # Convert to lowercase
    slug = text.lower()
    
    # Replace spaces and special chars with hyphens
    slug = re.sub(r'[^a-z0-9]+', '-', slug)
    
    # Remove leading/trailing hyphens
    slug = slug.strip('-')
    
    # Remove multiple consecutive hyphens
    slug = re.sub(r'-+', '-', slug)
    
    return slug


def get_upcoming_conferences(field_of_study=None, limit=20, days_ahead=90):
    """Get upcoming conferences within specified days"""
    today = getdate()
    end_date = add_days(today, days_ahead)
    
    filters = {
        "is_published": 1,
        "start_date": [">=", today],
        "start_date": ["<=", end_date]
    }
    
    if field_of_study:
        filters["field_of_study"] = field_of_study
    
    conferences = frappe.get_all(
        "Conference",
        filters=filters,
        fields=[
            "name", "title", "slug", "organizer", "conference_type",
            "field_of_study", "sponsorship_type", "academic_level",
            "city", "country", "is_virtual", "start_date", "end_date",
            "submission_deadline", "website_url", "short_description",
            "view_count", "save_count"
        ],
        order_by="start_date asc",
        limit=limit
    )
    
    return conferences


def get_trending_conferences(limit=10):
    """Get trending conferences based on views and saves"""
    # Conferences with most activity in last 7 days
    conferences = frappe.get_all(
        "Conference",
        filters={
            "is_published": 1,
            "start_date": [">=", getdate()]
        },
        fields=[
            "name", "title", "slug", "organizer", "field_of_study",
            "city", "country", "start_date", "view_count", "save_count"
        ],
        order_by="(view_count + save_count * 2) desc",
        limit=limit
    )
    
    return conferences


def get_fields_with_counts():
    """Get all fields of study with conference counts"""
    fields = frappe.get_all(
        "Field Of Study",
        filters={"is_active": 1},
        fields=["name", "field_name", "slug", "icon", "parent_field"]
    )
    
    # Add conference counts
    for field in fields:
        field["conference_count"] = frappe.db.count(
            "Conference",
            {"field_of_study": field["name"], "is_published": 1}
        )
    
    return fields


def increment_metric(doctype, name, field):
    """Increment a numeric field atomically"""
    frappe.db.sql(f"""
        UPDATE `tab{doctype}`
        SET {field} = COALESCE({field}, 0) + 1
        WHERE name = %s
    """, (name,))
    frappe.db.commit()


def format_conference_for_api(conference):
    """Format conference document for API response"""
    return {
        "id": conference.name,
        "title": conference.title,
        "slug": conference.slug,
        "organizer": conference.organizer,
        "type": conference.conference_type,
        "field": conference.field_of_study,
        "sponsorship": {
            "type": conference.sponsorship_type,
            "details": conference.sponsorship_details
        },
        "academic_level": conference.academic_level,
        "location": {
            "city": conference.city,
            "state": conference.state,
            "country": conference.country,
            "venue": conference.venue_name,
            "is_virtual": conference.is_virtual,
            "virtual_platform": conference.virtual_platform
        },
        "dates": {
            "start": str(conference.start_date) if conference.start_date else None,
            "end": str(conference.end_date) if conference.end_date else None,
            "submission_deadline": str(conference.submission_deadline) if conference.submission_deadline else None,
            "registration_deadline": str(conference.registration_deadline) if conference.registration_deadline else None
        },
        "urls": {
            "website": conference.website_url,
            "registration": conference.registration_url,
            "submission": conference.submission_url
        },
        "description": {
            "short": conference.short_description,
            "full": conference.description
        },
        "stats": {
            "views": conference.view_count or 0,
            "saves": conference.save_count or 0,
            "shares": conference.share_count or 0
        }
    }
