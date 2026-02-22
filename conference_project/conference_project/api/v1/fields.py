# Copyright (c) 2024, Conference Project and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import cint
from conference_project.utils.helpers import get_fields_with_counts


@frappe.whitelist(allow_guest=True)
def get_fields(include_counts=True):
    """
    Get all fields of study
    
    Args:
        include_counts: Include conference counts per field
    
    Returns:
        dict: {data: [...fields]}
    """
    try:
        if cint(include_counts):
            fields = get_fields_with_counts()
        else:
            fields = frappe.get_all(
                "Field Of Study",
                filters={"is_active": 1},
                fields=["name", "field_name", "slug", "icon", "parent_field", "description"]
            )
        
        # Organize into hierarchy
        parent_fields = [f for f in fields if not f.get("parent_field")]
        
        for parent in parent_fields:
            parent["subfields"] = [
                f for f in fields 
                if f.get("parent_field") == parent["name"]
            ]
        
        return {
            "data": parent_fields,
            "all_fields": fields
        }
        
    except Exception as e:
        frappe.log_error(f"Error in get_fields: {str(e)}")
        frappe.throw(_("Error fetching fields of study"), exc=e)


@frappe.whitelist(allow_guest=True)
def get_field(slug):
    """
    Get single field of study by slug
    
    Args:
        slug: Field slug
    
    Returns:
        dict: Field details with related conferences
    """
    try:
        if not slug:
            frappe.throw(_("Field slug is required"))
        
        field = frappe.get_doc("Field Of Study", {"slug": slug, "is_active": 1})
        
        # Get subfields
        subfields = frappe.get_all(
            "Field Of Study",
            filters={"parent_field": field.name, "is_active": 1},
            fields=["name", "field_name", "slug", "icon"]
        )
        
        # Get recent conferences in this field
        conferences = frappe.get_all(
            "Conference",
            filters={"field_of_study": field.name, "is_published": 1},
            fields=["name", "title", "slug", "start_date", "city", "country"],
            order_by="start_date asc",
            limit=10
        )
        
        return {
            "data": {
                "name": field.name,
                "field_name": field.field_name,
                "slug": field.slug,
                "icon": field.icon,
                "description": field.description,
                "parent_field": field.parent_field,
                "subfields": subfields,
                "upcoming_conferences": conferences
            }
        }
        
    except frappe.DoesNotExistError:
        frappe.throw(_("Field of study not found"), exc=frappe.DoesNotExistError)
    except Exception as e:
        frappe.log_error(f"Error in get_field: {str(e)}")
        frappe.throw(_("Error fetching field of study"), exc=e)
