# Copyright (c) 2024, Conference Project and contributors
# For license information, please see license.txt

import re
import frappe


def make_slug(text):
    """Generate URL-friendly slug from text"""
    if not text:
        return ""
    slug = text.lower()
    slug = re.sub(r'[^a-z0-9]+', '-', slug)
    slug = slug.strip('-')
    return re.sub(r'-+', '-', slug)


def after_install():
    """Run after app installation"""
    print("Setting up Conference Project...")
    create_fields_of_study()
    create_sample_data_sources()
    print("Conference Project setup complete!")


def create_fields_of_study():
    """Create default fields of study"""
    
    fields = [
        # STEM - Parent
        {"field_name": "STEM", "icon": "🔬", "description": "Science, Technology, Engineering, Mathematics"},
        
        # STEM - Children
        {"field_name": "Computer Science", "icon": "💻", "parent_field": "stem", 
         "description": "Algorithms, AI, Software Engineering, Systems"},
        {"field_name": "Artificial Intelligence", "icon": "🤖", "parent_field": "stem",
         "description": "Machine Learning, Deep Learning, NLP, Computer Vision"},
        {"field_name": "Data Science", "icon": "📊", "parent_field": "stem",
         "description": "Analytics, Statistics, Big Data, Visualization"},
        {"field_name": "Cybersecurity", "icon": "🔒", "parent_field": "stem",
         "description": "Information Security, Cryptography, Network Security"},
        {"field_name": "Electrical Engineering", "icon": "⚡", "parent_field": "stem",
         "description": "Electronics, Signal Processing, Power Systems"},
        {"field_name": "Mechanical Engineering", "icon": "⚙️", "parent_field": "stem",
         "description": "Robotics, Manufacturing, Thermodynamics"},
        {"field_name": "Civil Engineering", "icon": "🏗️", "parent_field": "stem",
         "description": "Structures, Transportation, Environmental Engineering"},
        {"field_name": "Biomedical Engineering", "icon": "🧬", "parent_field": "stem",
         "description": "Medical Devices, Biomechanics, Tissue Engineering"},
        {"field_name": "Physics", "icon": "⚛️", "parent_field": "stem",
         "description": "Quantum, Astrophysics, Condensed Matter"},
        {"field_name": "Mathematics", "icon": "📐", "parent_field": "stem",
         "description": "Pure Math, Applied Math, Statistics"},
        {"field_name": "Chemistry", "icon": "🧪", "parent_field": "stem",
         "description": "Organic, Inorganic, Physical Chemistry"},
        {"field_name": "Biology", "icon": "🧫", "parent_field": "stem",
         "description": "Molecular Biology, Genetics, Ecology"},
        
        # Life Sciences - Parent
        {"field_name": "Life Sciences", "icon": "🌿", "description": "Health, Medicine, Biology"},
        
        # Life Sciences - Children
        {"field_name": "Medicine", "icon": "⚕️", "parent_field": "life-sciences",
         "description": "Clinical Research, Public Health, Medical Education"},
        {"field_name": "Neuroscience", "icon": "🧠", "parent_field": "life-sciences",
         "description": "Brain Research, Cognitive Science, Neural Engineering"},
        {"field_name": "Pharmacy", "icon": "💊", "parent_field": "life-sciences",
         "description": "Drug Development, Pharmaceutical Sciences"},
        {"field_name": "Environmental Science", "icon": "🌍", "parent_field": "life-sciences",
         "description": "Climate, Sustainability, Conservation"},
        
        # Social Sciences - Parent
        {"field_name": "Social Sciences", "icon": "👥", "description": "Human Behavior and Society"},
        
        # Social Sciences - Children
        {"field_name": "Psychology", "icon": "🧘", "parent_field": "social-sciences",
         "description": "Clinical, Cognitive, Social Psychology"},
        {"field_name": "Economics", "icon": "📈", "parent_field": "social-sciences",
         "description": "Microeconomics, Macroeconomics, Development"},
        {"field_name": "Political Science", "icon": "🏛️", "parent_field": "social-sciences",
         "description": "International Relations, Policy, Governance"},
        {"field_name": "Sociology", "icon": "🏘️", "parent_field": "social-sciences",
         "description": "Social Structures, Culture, Demographics"},
        
        # Business - Parent
        {"field_name": "Business", "icon": "💼", "description": "Commerce, Management, Finance"},
        
        # Business - Children
        {"field_name": "Management", "icon": "📋", "parent_field": "business",
         "description": "Strategy, Operations, Leadership"},
        {"field_name": "Finance", "icon": "💰", "parent_field": "business",
         "description": "Investment, Banking, Financial Analysis"},
        {"field_name": "Marketing", "icon": "📣", "parent_field": "business",
         "description": "Digital Marketing, Consumer Behavior, Branding"},
        {"field_name": "Entrepreneurship", "icon": "🚀", "parent_field": "business",
         "description": "Startups, Innovation, Venture Capital"},
        
        # Arts & Humanities - Parent
        {"field_name": "Arts & Humanities", "icon": "🎨", "description": "Creative and Cultural Studies"},
        
        # Arts & Humanities - Children
        {"field_name": "Literature", "icon": "📚", "parent_field": "arts-humanities",
         "description": "Comparative Literature, Creative Writing"},
        {"field_name": "History", "icon": "📜", "parent_field": "arts-humanities",
         "description": "World History, Cultural History"},
        {"field_name": "Philosophy", "icon": "💭", "parent_field": "arts-humanities",
         "description": "Ethics, Logic, Metaphysics"},
        {"field_name": "Design", "icon": "✏️", "parent_field": "arts-humanities",
         "description": "UX/UI, Graphic Design, Industrial Design"},
        
        # Education - Parent
        {"field_name": "Education", "icon": "🎓", "description": "Teaching and Learning"},
        
        # Education - Children
        {"field_name": "Higher Education", "icon": "🏫", "parent_field": "education",
         "description": "University Teaching, Academic Research"},
        {"field_name": "EdTech", "icon": "💡", "parent_field": "education",
         "description": "Educational Technology, Online Learning"},
        
        # Law - Parent
        {"field_name": "Law", "icon": "⚖️", "description": "Legal Studies and Practice"},
        
        # Interdisciplinary
        {"field_name": "Interdisciplinary", "icon": "🔗", 
         "description": "Cross-disciplinary research and conferences"},
    ]
    
    for field_data in fields:
        # Generate slug from field_name
        field_data["slug"] = make_slug(field_data["field_name"])
        
        # Check if exists
        if not frappe.db.exists("Field Of Study", {"field_name": field_data["field_name"]}):
            doc = frappe.get_doc({
                "doctype": "Field Of Study",
                **field_data
            })
            doc.insert(ignore_permissions=True)
            print(f"  Created: {field_data['field_name']}")
    
    frappe.db.commit()
    print(f"Created {len(fields)} fields of study")


def create_sample_data_sources():
    """Create default data sources for scraping"""
    
    sources = [
        {
            "source_name": "WikiCFP",
            "source_url": "http://www.wikicfp.com/cfp/",
            "source_type": "Scraper",
            "is_active": 1,
            "fetch_frequency_hours": 24,
            "scrape_config": {
                "base_url": "http://www.wikicfp.com/cfp/",
                "list_selector": ".contsec table tr",
                "title_selector": "td:nth-child(1) a",
                "date_selector": "td:nth-child(2)",
                "location_selector": "td:nth-child(3)"
            }
        },
        {
            "source_name": "ConferenceAlerts",
            "source_url": "https://conferencealerts.com/",
            "source_type": "Scraper",
            "is_active": 1,
            "fetch_frequency_hours": 24,
            "scrape_config": {
                "base_url": "https://conferencealerts.com/",
                "list_selector": ".event-listing",
                "title_selector": ".event-title",
                "date_selector": ".event-date",
                "location_selector": ".event-location"
            }
        },
        {
            "source_name": "Eventbrite Academic",
            "source_url": "https://www.eventbriteapi.com/v3/",
            "source_type": "API",
            "is_active": 0,  # Needs API key
            "fetch_frequency_hours": 12,
            "scrape_config": {
                "endpoint": "/events/search/",
                "params": {
                    "categories": "102,113",
                    "q": "academic conference"
                }
            }
        }
    ]
    
    import json
    
    for source_data in sources:
        if not frappe.db.exists("Data Source", source_data["source_name"]):
            # Convert scrape_config to JSON string
            source_data["scrape_config"] = json.dumps(source_data["scrape_config"])
            
            doc = frappe.get_doc({
                "doctype": "Data Source",
                **source_data
            })
            doc.insert(ignore_permissions=True)
            print(f"  Created data source: {source_data['source_name']}")
    
    frappe.db.commit()
    print(f"Created {len(sources)} data sources")
