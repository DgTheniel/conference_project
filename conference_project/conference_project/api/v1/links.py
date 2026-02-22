# Copyright (c) 2024, Conference Project and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import cint


@frappe.whitelist(allow_guest=True)
def get_links(
    field=None,
    platform=None,
    content_type=None,
    featured_only=False,
    page=1,
    limit=20
):
    """
    Get curated links with filters
    
    Args:
        field: Field of study filter
        platform: Source platform (LinkedIn, X-Twitter, Instagram, etc.)
        content_type: Content type filter
        featured_only: Only return featured links
        page: Page number
        limit: Results per page
    
    Returns:
        dict: {data: [...], meta: {...}}
    """
    try:
        page = cint(page) or 1
        limit = min(cint(limit) or 20, 50)
        offset = (page - 1) * limit
        
        filters = {"is_verified": 1}
        
        if field:
            filters["field_of_study"] = field
        
        if platform:
            filters["source_platform"] = platform
        
        if content_type:
            filters["content_type"] = content_type
        
        if cint(featured_only):
            filters["is_featured"] = 1
        
        # Exclude expired links
        from frappe.utils import getdate
        filters["expires_at"] = [">=", getdate()]
        
        total = frappe.db.count("Curated Link", filters=filters)
        
        links = frappe.get_all(
            "Curated Link",
            filters=filters,
            fields=[
                "name", "title", "description", "external_url", "source_platform",
                "content_type", "thumbnail_url", "field_of_study", "related_conference",
                "tags", "posted_date", "is_featured", "click_count", "save_count"
            ],
            order_by="is_featured desc, posted_date desc",
            limit_start=offset,
            limit_page_length=limit
        )
        
        # Format for response
        data = []
        for link in links:
            data.append({
                "id": link.name,
                "title": link.title,
                "description": link.description,
                "url": link.external_url,
                "platform": link.source_platform,
                "content_type": link.content_type,
                "thumbnail": link.thumbnail_url,
                "field": link.field_of_study,
                "conference": link.related_conference,
                "tags": link.tags.split(",") if link.tags else [],
                "posted_date": str(link.posted_date) if link.posted_date else None,
                "is_featured": link.is_featured,
                "stats": {
                    "clicks": link.click_count or 0,
                    "saves": link.save_count or 0
                }
            })
        
        return {
            "data": data,
            "meta": {
                "total": total,
                "page": page,
                "limit": limit,
                "pages": (total + limit - 1) // limit if total else 0
            }
        }
        
    except Exception as e:
        frappe.log_error(f"Error in get_links: {str(e)}")
        frappe.throw(_("Error fetching curated links"), exc=e)


@frappe.whitelist(allow_guest=True)
def get_link(link_id):
    """
    Get single curated link and track click
    
    Args:
        link_id: Curated Link document name
    
    Returns:
        dict: Link details with redirect URL
    """
    try:
        if not link_id:
            frappe.throw(_("Link ID is required"))
        
        link = frappe.get_doc("Curated Link", link_id)
        
        if not link.is_verified:
            frappe.throw(_("Link not found"))
        
        # Increment click count
        link.increment_click_count()
        
        return {
            "data": {
                "id": link.name,
                "title": link.title,
                "description": link.description,
                "redirect_url": link.external_url,
                "platform": link.source_platform,
                "content_type": link.content_type,
                "thumbnail": link.thumbnail_url,
                "field": link.field_of_study,
                "posted_date": str(link.posted_date) if link.posted_date else None
            }
        }
        
    except frappe.DoesNotExistError:
        frappe.throw(_("Link not found"), exc=frappe.DoesNotExistError)
    except Exception as e:
        frappe.log_error(f"Error in get_link: {str(e)}")
        frappe.throw(_("Error fetching link"), exc=e)


@frappe.whitelist()
def submit_link(
    title,
    external_url,
    source_platform,
    content_type,
    description=None,
    thumbnail_url=None,
    field_of_study=None,
    related_conference=None,
    tags=None
):
    """
    Submit a new curated link (requires login)
    
    Community members can submit links which will be reviewed by moderators.
    
    Args:
        title: Link title
        external_url: URL to external content
        source_platform: Platform (LinkedIn, X-Twitter, etc.)
        content_type: Type of content
        description: Optional description
        thumbnail_url: Optional thumbnail
        field_of_study: Related field
        related_conference: Related conference if any
        tags: Comma-separated tags
    
    Returns:
        dict: {message, id}
    """
    try:
        user = frappe.session.user
        if user == "Guest":
            frappe.throw(_("Please login to submit links"))
        
        # Create unverified link (awaits moderation)
        doc = frappe.get_doc({
            "doctype": "Curated Link",
            "title": title,
            "external_url": external_url,
            "source_platform": source_platform,
            "content_type": content_type,
            "description": description,
            "thumbnail_url": thumbnail_url,
            "field_of_study": field_of_study,
            "related_conference": related_conference,
            "tags": tags,
            "submitted_by": user,
            "is_verified": 0,  # Requires moderation
            "is_featured": 0
        })
        doc.insert()
        
        return {
            "message": "Link submitted for review. Thank you!",
            "id": doc.name
        }
        
    except Exception as e:
        frappe.log_error(f"Error in submit_link: {str(e)}")
        frappe.throw(_("Error submitting link"), exc=e)


@frappe.whitelist()
def save_link(link_id):
    """Save a curated link for logged-in user"""
    try:
        user = frappe.session.user
        if user == "Guest":
            frappe.throw(_("Please login to save links"))
        
        link = frappe.get_doc("Curated Link", link_id)
        link.increment_save_count()
        
        # Could also create a separate SavedLink doctype for user's saved links
        # For now, just track the count
        
        return {"message": "Link saved successfully"}
        
    except Exception as e:
        frappe.log_error(f"Error in save_link: {str(e)}")
        frappe.throw(_("Error saving link"), exc=e)


@frappe.whitelist(allow_guest=True)
def get_platforms():
    """Get list of available platforms"""
    return {
        "data": [
            {"id": "LinkedIn", "name": "LinkedIn", "icon": "linkedin"},
            {"id": "X-Twitter", "name": "X (Twitter)", "icon": "twitter"},
            {"id": "Instagram", "name": "Instagram", "icon": "instagram"},
            {"id": "YouTube", "name": "YouTube", "icon": "youtube"},
            {"id": "Blog", "name": "Blog/Article", "icon": "file-text"},
            {"id": "Reddit", "name": "Reddit", "icon": "reddit"},
            {"id": "Other", "name": "Other", "icon": "link"}
        ]
    }
