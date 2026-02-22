import { create } from 'zustand';
import { persist } from 'zustand/middleware';

// Theme store
export const useThemeStore = create(
  persist(
    (set) => ({
      theme: 'dark',
      toggleTheme: () => set((state) => ({ 
        theme: state.theme === 'dark' ? 'light' : 'dark' 
      })),
      setTheme: (theme) => set({ theme }),
    }),
    {
      name: 'theme-storage',
    }
  )
);

// Search store
export const useSearchStore = create((set) => ({
  query: '',
  filters: {
    field: null,
    location: null,
    dateRange: null,
    mode: null, // 'in-person', 'virtual', 'hybrid'
  },
  recentSearches: [],
  setQuery: (query) => set({ query }),
  setFilters: (filters) => set((state) => ({ 
    filters: { ...state.filters, ...filters } 
  })),
  clearFilters: () => set({ 
    filters: { field: null, location: null, dateRange: null, mode: null } 
  }),
  addRecentSearch: (search) => set((state) => ({
    recentSearches: [search, ...state.recentSearches.filter(s => s !== search)].slice(0, 5)
  })),
}));

// User preferences store
export const usePreferencesStore = create(
  persist(
    (set) => ({
      savedConferences: [],
      preferredFields: [],
      toggleSavedConference: (conferenceId) => set((state) => ({
        savedConferences: state.savedConferences.includes(conferenceId)
          ? state.savedConferences.filter(id => id !== conferenceId)
          : [...state.savedConferences, conferenceId]
      })),
      setPreferredFields: (fields) => set({ preferredFields: fields }),
    }),
    {
      name: 'preferences-storage',
    }
  )
);
