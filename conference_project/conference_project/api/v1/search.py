# Copyright (c) 2024, Conference Project and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import cint


@frappe.whitelist(allow_guest=True)
def search(
    query,
    types=None,
    field=None,
    page=1,
    limit=20
):
    """
    Search across conferences and curated links
    
    Args:
        query: Search term
        types: Comma-separated types to search (conferences,links) - default both
        field: Filter by field of study
        page: Page number
        limit: Results per page
    
    Returns:
        dict: {data: {conferences: [...], links: [...]}, meta: {...}}
    """
    try:
        if not query or len(query) < 2:
            frappe.throw(_("Search query must be at least 2 characters"))
        
        page = cint(page) or 1
        limit = min(cint(limit) or 20, 50)
        offset = (page - 1) * limit
        
        search_types = (types or "conferences,links").split(",")
        results = {}
        
        # Search conferences
        if "conferences" in search_types:
            conf_filters = {"is_published": 1}
            if field:
                conf_filters["field_of_study"] = field
            
            conferences = frappe.get_all(
                "Conference",
                filters=conf_filters,
                or_filters=[
                    ["title", "like", f"%{query}%"],
                    ["short_description", "like", f"%{query}%"],
                    ["organizer", "like", f"%{query}%"],
                    ["city", "like", f"%{query}%"],
                    ["country", "like", f"%{query}%"]
                ],
                fields=[
                    "name", "title", "slug", "organizer", "field_of_study",
                    "start_date", "city", "country", "short_description"
                ],
                order_by="start_date asc",
                limit_start=offset,
                limit_page_length=limit
            )
            
            results["conferences"] = [
                {
                    "id": c.name,
                    "type": "conference",
                    "title": c.title,
                    "slug": c.slug,
                    "subtitle": c.organizer,
                    "field": c.field_of_study,
                    "date": str(c.start_date) if c.start_date else None,
                    "location": f"{c.city}, {c.country}" if c.city else c.country,
                    "description": c.short_description
                }
                for c in conferences
            ]
        
        # Search curated links
        if "links" in search_types:
            link_filters = {"is_verified": 1}
            if field:
                link_filters["field_of_study"] = field
            
            links = frappe.get_all(
                "Curated Link",
                filters=link_filters,
                or_filters=[
                    ["title", "like", f"%{query}%"],
                    ["description", "like", f"%{query}%"],
                    ["tags", "like", f"%{query}%"]
                ],
                fields=[
                    "name", "title", "description", "source_platform",
                    "field_of_study", "external_url"
                ],
                order_by="is_featured desc, posted_date desc",
                limit_start=offset,
                limit_page_length=limit
            )
            
            results["links"] = [
                {
                    "id": l.name,
                    "type": "link",
                    "title": l.title,
                    "subtitle": l.source_platform,
                    "field": l.field_of_study,
                    "description": l.description,
                    "url": l.external_url
                }
                for l in links
            ]
        
        return {
            "data": results,
            "meta": {
                "query": query,
                "types": search_types,
                "field": field,
                "page": page,
                "limit": limit
            }
        }
        
    except Exception as e:
        frappe.log_error(f"Error in search: {str(e)}")
        frappe.throw(_("Error performing search"), exc=e)


@frappe.whitelist(allow_guest=True)
def suggestions(query, limit=5):
    """
    Get search suggestions/autocomplete
    
    Args:
        query: Partial search term
        limit: Max suggestions
    
    Returns:
        dict: {data: [{text, type, id}, ...]}
    """
    try:
        if not query or len(query) < 2:
            return {"data": []}
        
        limit = min(cint(limit) or 5, 10)
        suggestions = []
        
        # Conference title suggestions
        conferences = frappe.get_all(
            "Conference",
            filters={
                "is_published": 1,
                "title": ["like", f"%{query}%"]
            },
            fields=["name", "title", "slug"],
            limit=limit
        )
        
        for c in conferences:
            suggestions.append({
                "text": c.title,
                "type": "conference",
                "id": c.slug
            })
        
        # Field of study suggestions
        if len(suggestions) < limit:
            fields = frappe.get_all(
                "Field Of Study",
                filters={
                    "is_active": 1,
                    "field_name": ["like", f"%{query}%"]
                },
                fields=["name", "field_name", "slug"],
                limit=limit - len(suggestions)
            )
            
            for f in fields:
                suggestions.append({
                    "text": f.field_name,
                    "type": "field",
                    "id": f.slug
                })
        
        return {"data": suggestions[:limit]}
        
    except Exception as e:
        frappe.log_error(f"Error in suggestions: {str(e)}")
        return {"data": []}


@frappe.whitelist(allow_guest=True)
def get_filters():
    """
    Get all available filter options
    
    Returns:
        dict: Available filters for conferences and links
    """
    try:
        # Get fields of study
        fields = frappe.get_all(
            "Field Of Study",
            filters={"is_active": 1},
            fields=["name", "field_name", "slug", "icon"],
            order_by="field_name asc"
        )
        
        # Get unique countries from conferences
        countries = frappe.db.sql("""
            SELECT DISTINCT country 
            FROM `tabConference` 
            WHERE is_published = 1 AND country IS NOT NULL
            ORDER BY country
        """, as_dict=True)
        
        # Get academic levels
        academic_levels = [
            "Undergraduate",
            "Masters", 
            "PhD",
            "Postdoc",
            "Faculty",
            "Industry Professional",
            "All Levels"
        ]
        
        # Get sponsorship types
        sponsorship_types = [
            "Fully Sponsored",
            "Partially Sponsored",
            "Registration Fee Waived",
            "Travel Grant Available",
            "Not Sponsored"
        ]
        
        # Get conference types
        conference_types = [
            "Academic Conference",
            "Workshop",
            "Symposium",
            "Summit",
            "Hackathon",
            "Competition",
            "Summer School",
            "Bootcamp",
            "Networking Event"
        ]
        
        return {
            "data": {
                "fields": fields,
                "countries": [c.country for c in countries],
                "academic_levels": academic_levels,
                "sponsorship_types": sponsorship_types,
                "conference_types": conference_types
            }
        }
        
    except Exception as e:
        frappe.log_error(f"Error in get_filters: {str(e)}")
        frappe.throw(_("Error fetching filters"), exc=e)
