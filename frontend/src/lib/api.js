// Frappe API client for Conference Discovery Platform

const API_BASE = '/api/method';

class FrappeAPI {
  constructor() {
    this.baseUrl = API_BASE;
  }

  async call(method, params = {}) {
    const url = `${this.baseUrl}/${method}`;
    
    try {
      const response = await fetch(url, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Accept': 'application/json',
        },
        body: JSON.stringify(params),
        credentials: 'include',
      });

      if (!response.ok) {
        throw new Error(`API Error: ${response.status}`);
      }

      const data = await response.json();
      return data.message;
    } catch (error) {
      console.error('API call failed:', error);
      throw error;
    }
  }

  // Conference APIs
  async getConferences(filters = {}) {
    return this.call('conference_project.api.v1.conferences.get_conferences', filters);
  }

  async getConference(slug) {
    return this.call('conference_project.api.v1.conferences.get_conference', { slug });
  }

  async getFeaturedConferences(limit = 6) {
    return this.call('conference_project.api.v1.conferences.get_featured_conferences', { limit });
  }

  async getUpcomingConferences(limit = 10) {
    return this.call('conference_project.api.v1.conferences.get_upcoming_conferences', { limit });
  }

  // Field of Study APIs
  async getFieldsOfStudy() {
    return this.call('conference_project.api.v1.fields.get_fields');
  }

  async getFieldBySlug(slug) {
    return this.call('conference_project.api.v1.fields.get_field', { slug });
  }

  // Search APIs
  async searchConferences(query, filters = {}) {
    return this.call('conference_project.api.v1.search.search_conferences', { 
      query,
      ...filters 
    });
  }

  async getSearchSuggestions(query) {
    return this.call('conference_project.api.v1.search.get_suggestions', { query });
  }

  // Curated Links APIs
  async getCuratedLinks(conferenceId = null, limit = 20) {
    return this.call('conference_project.api.v1.links.get_curated_links', {
      conference_id: conferenceId,
      limit
    });
  }

  async getLatestLinks(limit = 10) {
    return this.call('conference_project.api.v1.links.get_latest_links', { limit });
  }
}

export const api = new FrappeAPI();
export default api;
