# Copyright (c) 2024, Conference Project and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import getdate, add_days, cint
from conference_project.utils.helpers import format_conference_for_api, get_upcoming_conferences, get_trending_conferences


@frappe.whitelist(allow_guest=True)
def get_conferences(
    field=None,
    sponsorship=None,
    academic_level=None,
    country=None,
    is_virtual=None,
    start_date=None,
    end_date=None,
    search=None,
    page=1,
    limit=20
):
    """
    Get conferences with filters
    
    Args:
        field: Field of study filter
        sponsorship: Sponsorship type (Fully Sponsored, Partially Sponsored, etc.)
        academic_level: Target academic level
        country: Country filter
        is_virtual: Boolean for virtual conferences
        start_date: Filter conferences starting after this date
        end_date: Filter conferences starting before this date
        search: Search term for title/description
        page: Page number (1-indexed)
        limit: Results per page (max 100)
    
    Returns:
        dict: {data: [...], meta: {total, page, limit, pages}}
    """
    try:
        page = cint(page) or 1
        limit = min(cint(limit) or 20, 100)
        offset = (page - 1) * limit
        
        filters = {"is_published": 1}
        
        if field:
            filters["field_of_study"] = field
        
        if sponsorship:
            filters["sponsorship_type"] = sponsorship
        
        if academic_level:
            filters["academic_level"] = ["in", [academic_level, "All Levels"]]
        
        if country:
            filters["country"] = country
        
        if is_virtual is not None:
            filters["is_virtual"] = cint(is_virtual)
        
        if start_date:
            filters["start_date"] = [">=", getdate(start_date)]
        else:
            # Default: only future conferences
            filters["start_date"] = [">=", getdate()]
        
        if end_date:
            filters["start_date"] = ["<=", getdate(end_date)]
        
        # Build query
        or_filters = None
        if search:
            or_filters = [
                ["title", "like", f"%{search}%"],
                ["short_description", "like", f"%{search}%"],
                ["organizer", "like", f"%{search}%"]
            ]
        
        # Get total count
        total = frappe.db.count("Conference", filters=filters)
        
        # Get conferences
        conferences = frappe.get_all(
            "Conference",
            filters=filters,
            or_filters=or_filters,
            fields=[
                "name", "title", "slug", "organizer", "conference_type",
                "field_of_study", "sponsorship_type", "sponsorship_details",
                "academic_level", "city", "state", "country", "is_virtual",
                "virtual_platform", "venue_name", "start_date", "end_date",
                "submission_deadline", "registration_deadline", "website_url",
                "registration_url", "submission_url", "short_description",
                "description", "view_count", "save_count", "share_count"
            ],
            order_by="start_date asc",
            limit_start=offset,
            limit_page_length=limit
        )
        
        # Format response
        data = [format_conference_for_api(c) for c in conferences]
        
        return {
            "data": data,
            "meta": {
                "total": total,
                "page": page,
                "limit": limit,
                "pages": (total + limit - 1) // limit
            }
        }
        
    except Exception as e:
        frappe.log_error(f"Error in get_conferences: {str(e)}")
        frappe.throw(_("Error fetching conferences"), exc=e)


@frappe.whitelist(allow_guest=True)
def get_conference(slug):
    """
    Get single conference by slug
    
    Args:
        slug: Conference slug
    
    Returns:
        dict: Conference details
    """
    try:
        if not slug:
            frappe.throw(_("Conference slug is required"))
        
        conference = frappe.get_doc("Conference", {"slug": slug, "is_published": 1})
        
        # Increment view count
        conference.increment_view_count()
        
        return {
            "data": format_conference_for_api(conference)
        }
        
    except frappe.DoesNotExistError:
        frappe.throw(_("Conference not found"), exc=frappe.DoesNotExistError)
    except Exception as e:
        frappe.log_error(f"Error in get_conference: {str(e)}")
        frappe.throw(_("Error fetching conference"), exc=e)


@frappe.whitelist(allow_guest=True)
def get_upcoming(field=None, limit=20):
    """Get upcoming conferences"""
    try:
        limit = min(cint(limit) or 20, 50)
        conferences = get_upcoming_conferences(field_of_study=field, limit=limit)
        return {"data": conferences}
    except Exception as e:
        frappe.log_error(f"Error in get_upcoming: {str(e)}")
        frappe.throw(_("Error fetching upcoming conferences"), exc=e)


@frappe.whitelist(allow_guest=True)
def get_trending(limit=10):
    """Get trending conferences"""
    try:
        limit = min(cint(limit) or 10, 20)
        conferences = get_trending_conferences(limit=limit)
        return {"data": conferences}
    except Exception as e:
        frappe.log_error(f"Error in get_trending: {str(e)}")
        frappe.throw(_("Error fetching trending conferences"), exc=e)


@frappe.whitelist()
def save_conference(conference_id, notes=None, reminder_date=None):
    """
    Save a conference for logged-in user
    
    Args:
        conference_id: Conference document name
        notes: Optional notes
        reminder_date: Optional reminder date
    """
    try:
        user = frappe.session.user
        if user == "Guest":
            frappe.throw(_("Please login to save conferences"))
        
        # Check if already saved
        existing = frappe.db.exists("Saved Conference", {
            "user": user,
            "conference": conference_id
        })
        
        if existing:
            frappe.throw(_("Conference already saved"))
        
        # Create saved conference
        doc = frappe.get_doc({
            "doctype": "Saved Conference",
            "user": user,
            "conference": conference_id,
            "notes": notes,
            "reminder_date": reminder_date
        })
        doc.insert()
        
        return {"message": "Conference saved successfully", "id": doc.name}
        
    except Exception as e:
        frappe.log_error(f"Error in save_conference: {str(e)}")
        frappe.throw(_("Error saving conference"), exc=e)


@frappe.whitelist()
def unsave_conference(conference_id):
    """Remove saved conference"""
    try:
        user = frappe.session.user
        if user == "Guest":
            frappe.throw(_("Please login"))
        
        saved = frappe.db.get_value("Saved Conference", {
            "user": user,
            "conference": conference_id
        })
        
        if saved:
            frappe.delete_doc("Saved Conference", saved)
            return {"message": "Conference removed from saved"}
        else:
            frappe.throw(_("Conference not in saved list"))
            
    except Exception as e:
        frappe.log_error(f"Error in unsave_conference: {str(e)}")
        frappe.throw(_("Error removing saved conference"), exc=e)


@frappe.whitelist()
def get_saved_conferences():
    """Get all saved conferences for current user"""
    try:
        user = frappe.session.user
        if user == "Guest":
            frappe.throw(_("Please login"))
        
        saved = frappe.get_all(
            "Saved Conference",
            filters={"user": user},
            fields=["conference", "notes", "reminder_date", "is_applied", "saved_at"]
        )
        
        # Get conference details
        for item in saved:
            conf = frappe.get_doc("Conference", item.conference)
            item["conference_details"] = {
                "title": conf.title,
                "slug": conf.slug,
                "start_date": str(conf.start_date) if conf.start_date else None,
                "location": f"{conf.city}, {conf.country}" if conf.city else conf.country
            }
        
        return {"data": saved}
        
    except Exception as e:
        frappe.log_error(f"Error in get_saved_conferences: {str(e)}")
        frappe.throw(_("Error fetching saved conferences"), exc=e)


@frappe.whitelist(allow_guest=True)
def track_share(conference_id, platform=None):
    """Track conference share"""
    try:
        if frappe.db.exists("Conference", conference_id):
            from conference_project.utils.helpers import increment_metric
            increment_metric("Conference", conference_id, "share_count")
            return {"message": "Share tracked"}
        else:
            frappe.throw(_("Conference not found"))
    except Exception as e:
        frappe.log_error(f"Error in track_share: {str(e)}")
        frappe.throw(_("Error tracking share"), exc=e)
