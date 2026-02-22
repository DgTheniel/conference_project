import { useState, useEffect } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { 
  Search, 
  ArrowRight, 
  Sparkles, 
  Globe, 
  Users, 
  Calendar,
  Zap,
  BookOpen,
  TrendingUp,
  ChevronRight
} from 'lucide-react';
import { Button, Badge, Card } from '@/components/ui';
import { ConferenceCard, ConferenceCardSkeleton } from '@/components/conferences';
import { cn } from '@/lib/utils';

// Mock data for initial display (will be replaced with API data)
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
];

const popularFields = [
  { name: 'Machine Learning', count: 245, icon: '🤖' },
  { name: 'Data Science', count: 189, icon: '📊' },
  { name: 'Cybersecurity', count: 156, icon: '🔐' },
  { name: 'Biotechnology', count: 134, icon: '🧬' },
  { name: 'Sustainable Energy', count: 98, icon: '⚡' },
  { name: 'Healthcare', count: 87, icon: '🏥' },
];

const stats = [
  { label: 'Conferences', value: '2,500+', icon: Calendar },
  { label: 'Fields of Study', value: '150+', icon: BookOpen },
  { label: 'Countries', value: '80+', icon: Globe },
  { label: 'Community Members', value: '50K+', icon: Users },
];

export default function HomePage() {
  const [searchQuery, setSearchQuery] = useState('');
  const [isLoading, setIsLoading] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    // Simulate loading
    const timer = setTimeout(() => setIsLoading(false), 1000);
    return () => clearTimeout(timer);
  }, []);

  const handleSearch = (e) => {
    e.preventDefault();
    if (searchQuery.trim()) {
      navigate(`/search?q=${encodeURIComponent(searchQuery)}`);
    }
  };

  return (
    <div className="relative">
      {/* Hero Section */}
      <section className="relative min-h-[85vh] flex items-center justify-center overflow-hidden">
        {/* Animated Background */}
        <div className="absolute inset-0 animated-gradient" />
        
        {/* Gradient Orbs */}
        <div className="absolute top-1/4 left-1/4 w-72 h-72 bg-indigo-500/20 rounded-full blur-3xl float" />
        <div className="absolute bottom-1/4 right-1/4 w-72 h-72 bg-purple-500/20 rounded-full blur-3xl float" style={{ animationDelay: '-3s' }} />
        <div className="absolute top-1/2 right-1/3 w-48 h-48 bg-pink-500/20 rounded-full blur-3xl float" style={{ animationDelay: '-1.5s' }} />

        {/* Content */}
        <div className="relative z-10 w-full max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
          <motion.div
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
            className="flex flex-col items-center text-center"
          >
            {/* Badge */}
            <Badge variant="gradient" size="md" className="mb-5" icon={Sparkles}>
              Discover Your Next Academic Adventure
            </Badge>

            {/* Heading */}
            <h1 className="text-3xl sm:text-4xl md:text-6xl font-bold mb-5 leading-tight">
              Find the{' '}
              <span className="gradient-text">Perfect Conference</span>
              <br />
              for Your Research
            </h1>

            {/* Subheading */}
            <p className="text-base sm:text-lg text-[var(--text-secondary)] max-w-xl mx-auto mb-8">
              Explore thousands of academic conferences across all fields of study. 
              Connect with researchers worldwide and advance your career.
            </p>

            {/* Search Bar */}
            <form onSubmit={handleSearch} className="w-full max-w-5xl mx-auto mb-16">
              <div className="relative group">
                <div className="absolute -inset-2 bg-gradient-to-r from-indigo-500 via-purple-500 to-pink-500 rounded-3xl blur-lg opacity-40 group-hover:opacity-60 transition-opacity" />
                <div className="relative flex items-center bg-[var(--bg-secondary)] rounded-3xl border-2 border-[var(--border-color)] overflow-hidden shadow-2xl">
                  <Search className="w-8 h-8 text-[var(--text-muted)] ml-8" />
                  <input
                    type="text"
                    value={searchQuery}
                    onChange={(e) => setSearchQuery(e.target.value)}
                    placeholder="Search conferences, topics, locations..."
                    className="flex-1 bg-transparent text-[var(--text-primary)] text-2xl px-6 py-7 focus:outline-none placeholder:text-[var(--text-muted)]"
                  />
                  <Button 
                    type="submit"
                    size="xl" 
                    className="m-2.5"
                    icon={ArrowRight}
                    iconPosition="right"
                  >
                    Search
                  </Button>
                </div>
              </div>
            </form>

            {/* Quick Links */}
            <div className="flex flex-wrap justify-center gap-3 mt-2">
              <span className="text-[var(--text-muted)] text-sm">Popular:</span>
              {['AI Conference', 'Machine Learning', 'Data Science', 'Virtual Events'].map((term) => (
                <Link
                  key={term}
                  to={`/search?q=${encodeURIComponent(term)}`}
                  className="text-sm text-[var(--text-secondary)] hover:text-[var(--accent-primary)] transition-colors"
                >
                  {term}
                </Link>
              ))}
            </div>
          </motion.div>
        </div>

        {/* Scroll Indicator */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 1 }}
          className="absolute bottom-8 left-1/2 -translate-x-1/2"
        >
          <motion.div
            animate={{ y: [0, 8, 0] }}
            transition={{ repeat: Infinity, duration: 1.5 }}
            className="w-6 h-10 rounded-full border-2 border-[var(--text-muted)] flex items-start justify-center p-2"
          >
            <div className="w-1.5 h-2 bg-[var(--text-muted)] rounded-full" />
          </motion.div>
        </motion.div>
      </section>

      {/* Stats Section */}
      <section className="py-16 bg-[var(--bg-secondary)]/50">
        <div className="w-full max-w-7xl mx-auto px-8 sm:px-12 lg:px-16">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-8 place-items-center">
            {stats.map(({ label, value, icon: Icon }, index) => (
              <motion.div
                key={label}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                transition={{ delay: index * 0.1 }}
                viewport={{ once: true }}
                className="text-center"
              >
                <div className="inline-flex p-3 rounded-xl bg-gradient-to-br from-indigo-500/10 to-purple-500/10 mb-4">
                  <Icon className="w-7 h-7 text-[var(--accent-primary)]" />
                </div>
                <div className="text-3xl font-bold text-[var(--text-primary)] mb-1">
                  {value}
                </div>
                <div className="text-sm text-[var(--text-muted)]">{label}</div>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* Featured Conferences */}
      <section className="py-16 md:py-24">
        <div className="w-full max-w-7xl mx-auto px-8 sm:px-12 lg:px-16">
          <div className="flex flex-col items-center text-center mb-10">
            <Badge variant="primary" size="sm" className="mb-3" icon={Zap}>
              Featured
            </Badge>
            <h2 className="text-2xl md:text-3xl font-bold text-[var(--text-primary)] mb-4">
              Upcoming Conferences
            </h2>
            <Link to="/explore">
              <Button variant="ghost" size="sm" icon={ChevronRight} iconPosition="right">
                View All
              </Button>
            </Link>
          </div>

          <div className="grid md:grid-cols-2 xl:grid-cols-3 gap-6 w-full place-items-center">
            {isLoading ? (
              <>
                <ConferenceCardSkeleton />
                <ConferenceCardSkeleton />
                <ConferenceCardSkeleton />
              </>
            ) : (
              mockConferences.map((conf, index) => (
                <motion.div
                  key={conf.name}
                  initial={{ opacity: 0, y: 20 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  transition={{ delay: index * 0.1 }}
                  viewport={{ once: true }}
                  className="flex w-full justify-center"
                >
                  <ConferenceCard conference={conf} featured={index === 0} />
                </motion.div>
              ))
            )}
          </div>
        </div>
      </section>

      {/* Popular Fields */}
      <section className="pt-24 pb-16 md:pt-32 md:pb-24 bg-[var(--bg-secondary)]/50">
        <div className="w-full max-w-7xl mx-auto px-8 sm:px-12 lg:px-16">
          <div className="flex flex-col items-center text-center mb-12">
            <Badge variant="purple" size="sm" className="mb-4" icon={TrendingUp}>
              Popular
            </Badge>
            <h2 className="text-2xl md:text-3xl lg:text-4xl font-bold text-[var(--text-primary)] mb-4">
              Explore by Field of Study
            </h2>
            <p className="text-[var(--text-secondary)] max-w-2xl text-sm md:text-base">
              Browse conferences organized by your area of interest
            </p>
          </div>

          <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-4 w-full place-items-center">
            {popularFields.map(({ name, count, icon }, index) => (
              <motion.div
                key={name}
                initial={{ opacity: 0, scale: 0.9 }}
                whileInView={{ opacity: 1, scale: 1 }}
                transition={{ delay: index * 0.05 }}
                viewport={{ once: true }}
                className="flex w-full justify-center"
              >
                <Link
                  to={`/fields/${name.toLowerCase().replace(/\s+/g, '-')}`}
                  className="flex flex-col items-center justify-center w-full p-5 rounded-xl bg-[var(--bg-card)] border border-[var(--border-color)] hover:border-[var(--accent-primary)]/30 hover:shadow-lg transition-all duration-200 text-center group min-h-[140px]"
                >
                  <span className="text-4xl mb-3 block">{icon}</span>
                  <h3 className="font-semibold text-sm text-[var(--text-primary)] mb-1 group-hover:text-[var(--accent-primary)] transition-colors leading-tight">
                    {name}
                  </h3>
                  <p className="text-xs text-[var(--text-muted)]">{count} events</p>
                </Link>
              </motion.div>
            ))}
          </div>

          <div className="text-center mt-8">
            <Link to="/fields">
              <Button variant="outline" size="md" icon={ArrowRight} iconPosition="right">
                Browse All Fields
              </Button>
            </Link>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20 md:py-24">
        <div className="w-full max-w-4xl mx-auto px-8 sm:px-12 lg:px-16">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="relative overflow-hidden rounded-3xl bg-gradient-to-br from-indigo-500 via-purple-500 to-pink-500 p-1"
          >
            <div className="relative bg-[var(--bg-primary)] rounded-[calc(1.5rem-4px)] p-10 md:p-12 flex flex-col items-center justify-center text-center">
              <Sparkles className="w-12 h-12 text-[var(--accent-primary)] mb-5" />
              <h2 className="text-2xl md:text-3xl font-bold text-[var(--text-primary)] mb-4">
                Never Miss a Conference Again
              </h2>
              <p className="text-base md:text-lg text-[var(--text-secondary)] max-w-xl mb-8 leading-relaxed">
                Get personalized recommendations based on your research interests. 
                Stay updated with deadline reminders and curated content.
              </p>
              <div className="flex flex-col sm:flex-row gap-4 justify-center items-center">
                <Button size="xl">
                  Get Started Free
                </Button>
                <Button variant="outline" size="xl">
                  Learn More
                </Button>
              </div>
            </div>
          </motion.div>
        </div>
      </section>
    </div>
  );
}
