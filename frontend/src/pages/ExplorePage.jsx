import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { 
  Search, 
  Filter, 
  Grid, 
  List, 
  Calendar,
  SlidersHorizontal,
  X
} from 'lucide-react';
import { Button, Badge, Card } from '@/components/ui';
import { ConferenceCard, ConferenceCardSkeleton } from '@/components/conferences';
import { useSearchStore } from '@/stores';
import { cn } from '@/lib/utils';

// Mock data
const mockConferences = [
  {
    name: 'conf-1',
    slug: 'icml-2025',
    title: 'International Conference on Machine Learning (ICML 2025)',
    description: 'Premier gathering of professionals dedicated to the advancement of machine learning.',
    field_of_study_name: 'Machine Learning',
    start_date: '2025-07-21',
    end_date: '2025-07-27',
    location: 'Vienna',
    country: 'Austria',
    mode: 'Hybrid',
    website: 'https://icml.cc',
  },
  {
    name: 'conf-2',
    slug: 'neurips-2025',
    title: 'Neural Information Processing Systems (NeurIPS 2025)',
    description: 'Leading conference in neural information processing and machine learning research.',
    field_of_study_name: 'Artificial Intelligence',
    start_date: '2025-12-08',
    end_date: '2025-12-14',
    location: 'New Orleans',
    country: 'USA',
    mode: 'In-Person',
    website: 'https://neurips.cc',
  },
  {
    name: 'conf-3',
    slug: 'chi-2025',
    title: 'ACM CHI Conference on Human Factors in Computing Systems',
    description: 'World\'s premier conference on human-computer interaction.',
    field_of_study_name: 'Human-Computer Interaction',
    start_date: '2025-04-26',
    end_date: '2025-05-01',
    location: 'Yokohama',
    country: 'Japan',
    mode: 'Hybrid',
    website: 'https://chi2025.acm.org',
  },
  {
    name: 'conf-4',
    slug: 'cvpr-2025',
    title: 'IEEE/CVF Conference on Computer Vision and Pattern Recognition',
    description: 'The premier annual computer vision event comprising the main conference and workshops.',
    field_of_study_name: 'Computer Vision',
    start_date: '2025-06-14',
    end_date: '2025-06-19',
    location: 'Nashville',
    country: 'USA',
    mode: 'In-Person',
    website: 'https://cvpr.thecvf.com',
  },
  {
    name: 'conf-5',
    slug: 'acl-2025',
    title: 'Annual Meeting of the Association for Computational Linguistics',
    description: 'Leading conference in natural language processing and computational linguistics.',
    field_of_study_name: 'Natural Language Processing',
    start_date: '2025-08-03',
    end_date: '2025-08-08',
    location: 'Dublin',
    country: 'Ireland',
    mode: 'Hybrid',
    website: 'https://2025.aclweb.org',
  },
  {
    name: 'conf-6',
    slug: 'sigmod-2025',
    title: 'ACM SIGMOD International Conference on Management of Data',
    description: 'Premier conference on database systems research.',
    field_of_study_name: 'Database Systems',
    start_date: '2025-06-22',
    end_date: '2025-06-27',
    location: 'Berlin',
    country: 'Germany',
    mode: 'In-Person',
    website: 'https://sigmod2025.org',
  },
];

const filterOptions = {
  modes: ['In-Person', 'Virtual', 'Hybrid'],
  regions: ['North America', 'Europe', 'Asia', 'Oceania', 'South America', 'Africa'],
  fields: ['Machine Learning', 'Artificial Intelligence', 'Data Science', 'Computer Vision', 'NLP', 'HCI'],
};

export default function ExplorePage() {
  const [isLoading, setIsLoading] = useState(true);
  const [viewMode, setViewMode] = useState('grid');
  const [showFilters, setShowFilters] = useState(false);
  const { filters, setFilters, clearFilters } = useSearchStore();
  const [activeFilters, setActiveFilters] = useState({
    mode: null,
    region: null,
    field: null,
  });

  useEffect(() => {
    const timer = setTimeout(() => setIsLoading(false), 800);
    return () => clearTimeout(timer);
  }, []);

  const hasActiveFilters = Object.values(activeFilters).some(v => v !== null);

  return (
    <div className="min-h-screen py-8">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl md:text-4xl font-bold text-[var(--text-primary)] mb-2">
            Explore Conferences
          </h1>
          <p className="text-[var(--text-secondary)]">
            Discover upcoming academic conferences across all fields of study
          </p>
        </div>

        {/* Toolbar */}
        <div className="flex flex-col sm:flex-row gap-4 mb-6">
          {/* Search */}
          <div className="flex-1 relative">
            <Search className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-[var(--text-muted)]" />
            <input
              type="text"
              placeholder="Search conferences..."
              className="w-full bg-[var(--bg-tertiary)] border border-[var(--border-color)] rounded-xl pl-12 pr-4 py-3 text-[var(--text-primary)] placeholder:text-[var(--text-muted)] focus:outline-none focus:border-[var(--accent-primary)]"
            />
          </div>

          {/* Controls */}
          <div className="flex gap-2">
            <Button
              variant={showFilters ? 'primary' : 'secondary'}
              onClick={() => setShowFilters(!showFilters)}
              icon={SlidersHorizontal}
            >
              Filters
              {hasActiveFilters && (
                <span className="ml-2 w-5 h-5 rounded-full bg-white/20 text-xs flex items-center justify-center">
                  {Object.values(activeFilters).filter(v => v !== null).length}
                </span>
              )}
            </Button>
            
            <div className="flex border border-[var(--border-color)] rounded-xl overflow-hidden">
              <button
                onClick={() => setViewMode('grid')}
                className={cn(
                  'p-3 transition-colors',
                  viewMode === 'grid' 
                    ? 'bg-[var(--accent-primary)] text-white' 
                    : 'bg-[var(--bg-tertiary)] text-[var(--text-muted)] hover:text-[var(--text-primary)]'
                )}
              >
                <Grid className="w-5 h-5" />
              </button>
              <button
                onClick={() => setViewMode('list')}
                className={cn(
                  'p-3 transition-colors',
                  viewMode === 'list' 
                    ? 'bg-[var(--accent-primary)] text-white' 
                    : 'bg-[var(--bg-tertiary)] text-[var(--text-muted)] hover:text-[var(--text-primary)]'
                )}
              >
                <List className="w-5 h-5" />
              </button>
            </div>
          </div>
        </div>

        {/* Filters Panel */}
        {showFilters && (
          <motion.div
            initial={{ opacity: 0, height: 0 }}
            animate={{ opacity: 1, height: 'auto' }}
            exit={{ opacity: 0, height: 0 }}
            className="mb-6"
          >
            <Card className="p-6">
              <div className="flex items-center justify-between mb-4">
                <h3 className="font-semibold text-[var(--text-primary)]">Filters</h3>
                {hasActiveFilters && (
                  <button
                    onClick={() => setActiveFilters({ mode: null, region: null, field: null })}
                    className="text-sm text-[var(--accent-primary)] hover:underline"
                  >
                    Clear all
                  </button>
                )}
              </div>
              
              <div className="grid sm:grid-cols-3 gap-6">
                {/* Mode Filter */}
                <div>
                  <label className="block text-sm text-[var(--text-muted)] mb-2">Mode</label>
                  <div className="flex flex-wrap gap-2">
                    {filterOptions.modes.map((mode) => (
                      <button
                        key={mode}
                        onClick={() => setActiveFilters(f => ({ ...f, mode: f.mode === mode ? null : mode }))}
                        className={cn(
                          'px-3 py-1.5 rounded-lg text-sm transition-colors',
                          activeFilters.mode === mode
                            ? 'bg-[var(--accent-primary)] text-white'
                            : 'bg-[var(--bg-tertiary)] text-[var(--text-secondary)] hover:text-[var(--text-primary)]'
                        )}
                      >
                        {mode}
                      </button>
                    ))}
                  </div>
                </div>

                {/* Region Filter */}
                <div>
                  <label className="block text-sm text-[var(--text-muted)] mb-2">Region</label>
                  <div className="flex flex-wrap gap-2">
                    {filterOptions.regions.slice(0, 4).map((region) => (
                      <button
                        key={region}
                        onClick={() => setActiveFilters(f => ({ ...f, region: f.region === region ? null : region }))}
                        className={cn(
                          'px-3 py-1.5 rounded-lg text-sm transition-colors',
                          activeFilters.region === region
                            ? 'bg-[var(--accent-primary)] text-white'
                            : 'bg-[var(--bg-tertiary)] text-[var(--text-secondary)] hover:text-[var(--text-primary)]'
                        )}
                      >
                        {region}
                      </button>
                    ))}
                  </div>
                </div>

                {/* Field Filter */}
                <div>
                  <label className="block text-sm text-[var(--text-muted)] mb-2">Field</label>
                  <div className="flex flex-wrap gap-2">
                    {filterOptions.fields.slice(0, 4).map((field) => (
                      <button
                        key={field}
                        onClick={() => setActiveFilters(f => ({ ...f, field: f.field === field ? null : field }))}
                        className={cn(
                          'px-3 py-1.5 rounded-lg text-sm transition-colors',
                          activeFilters.field === field
                            ? 'bg-[var(--accent-primary)] text-white'
                            : 'bg-[var(--bg-tertiary)] text-[var(--text-secondary)] hover:text-[var(--text-primary)]'
                        )}
                      >
                        {field}
                      </button>
                    ))}
                  </div>
                </div>
              </div>
            </Card>
          </motion.div>
        )}

        {/* Active Filters Tags */}
        {hasActiveFilters && (
          <div className="flex flex-wrap gap-2 mb-6">
            {Object.entries(activeFilters).map(([key, value]) => 
              value && (
                <Badge 
                  key={key} 
                  variant="primary" 
                  className="cursor-pointer"
                  onClick={() => setActiveFilters(f => ({ ...f, [key]: null }))}
                >
                  {value}
                  <X className="w-3 h-3 ml-1" />
                </Badge>
              )
            )}
          </div>
        )}

        {/* Results */}
        <div className="mb-4 text-sm text-[var(--text-muted)]">
          Showing {mockConferences.length} conferences
        </div>

        <div className={cn(
          'grid gap-6',
          viewMode === 'grid' ? 'md:grid-cols-2 lg:grid-cols-3' : 'grid-cols-1'
        )}>
          {isLoading ? (
            Array.from({ length: 6 }).map((_, i) => (
              <ConferenceCardSkeleton key={i} />
            ))
          ) : (
            mockConferences.map((conf, index) => (
              <motion.div
                key={conf.name}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: index * 0.05 }}
              >
                <ConferenceCard conference={conf} />
              </motion.div>
            ))
          )}
        </div>

        {/* Load More */}
        {!isLoading && (
          <div className="mt-10 text-center">
            <Button variant="outline" size="lg">
              Load More Conferences
            </Button>
          </div>
        )}
      </div>
    </div>
  );
}
