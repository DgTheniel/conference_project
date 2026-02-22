import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { 
  Calendar, 
  MapPin, 
  Users, 
  Bookmark, 
  BookmarkCheck,
  ExternalLink,
  Globe,
  Video
} from 'lucide-react';
import { Card, Badge, Button } from '@/components/ui';
import { cn, formatDateRange, getDaysUntil, truncateText } from '@/lib/utils';
import { usePreferencesStore } from '@/stores';

export default function ConferenceCard({ conference, featured = false }) {
  const { savedConferences, toggleSavedConference } = usePreferencesStore();
  const isSaved = savedConferences.includes(conference.name);
  const daysUntil = getDaysUntil(conference.start_date);

  const getModeIcon = () => {
    switch (conference.mode) {
      case 'Virtual':
        return <Video className="w-3.5 h-3.5" />;
      case 'Hybrid':
        return <Globe className="w-3.5 h-3.5" />;
      default:
        return <MapPin className="w-3.5 h-3.5" />;
    }
  };

  const getModeVariant = () => {
    switch (conference.mode) {
      case 'Virtual':
        return 'primary';
      case 'Hybrid':
        return 'purple';
      default:
        return 'default';
    }
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      whileHover={{ y: -4 }}
      transition={{ duration: 0.2 }}
      className="flex w-full"
    >
      <Card 
        className={cn(
          'relative group p-5 sm:p-6 flex flex-col w-full',
          featured && 'border-[var(--accent-primary)]/30'
        )}
        hover={false}
        padding={false}
      >
        {/* Featured Badge */}
        {featured && (
          <div className="absolute -top-px -left-px -right-px">
            <div className="h-1 bg-gradient-to-r from-indigo-500 via-purple-500 to-pink-500 rounded-t-xl" />
          </div>
        )}

        {/* Header */}
        <div className="flex items-start justify-between gap-3 mb-3">
          <div className="flex-1 min-w-0">
            {/* Field Badge */}
            <Badge variant="gradient" size="sm" className="mb-2">
              {conference.field_of_study_name || 'Academic'}
            </Badge>
            
            {/* Title */}
            <Link to={`/conference/${conference.slug}`}>
              <h3 className="text-base font-semibold text-[var(--text-primary)] group-hover:text-[var(--accent-primary)] transition-colors line-clamp-2 leading-snug">
                {conference.title}
              </h3>
            </Link>
          </div>

          {/* Save Button */}
          <button
            onClick={() => toggleSavedConference(conference.name)}
            className={cn(
              'p-2 rounded-xl transition-all duration-200',
              isSaved 
                ? 'bg-[var(--accent-primary)]/10 text-[var(--accent-primary)]' 
                : 'text-[var(--text-muted)] hover:text-[var(--accent-primary)] hover:bg-[var(--bg-glass)]'
            )}
            aria-label={isSaved ? 'Remove from saved' : 'Save conference'}
          >
            {isSaved ? (
              <BookmarkCheck className="w-5 h-5" />
            ) : (
              <Bookmark className="w-5 h-5" />
            )}
          </button>
        </div>

        {/* Description */}
        {conference.description && (
          <p className="text-sm text-[var(--text-secondary)] mb-4 line-clamp-2 leading-relaxed">
            {truncateText(conference.description, 100)}
          </p>
        )}

        {/* Meta Info */}
        <div className="flex flex-wrap items-center gap-2 mb-3">
          {/* Date */}
          <div className="flex items-center gap-1.5 text-sm text-[var(--text-muted)]">
            <Calendar className="w-4 h-4" />
            <span>{formatDateRange(conference.start_date, conference.end_date)}</span>
          </div>

          {/* Mode */}
          <Badge variant={getModeVariant()} size="sm" icon={getModeIcon}>
            {conference.mode || 'In-Person'}
          </Badge>

          {/* Days Until */}
          {daysUntil !== null && daysUntil > 0 && (
            <Badge 
              variant={daysUntil <= 7 ? 'warning' : 'success'} 
              size="sm"
            >
              {daysUntil === 1 ? 'Tomorrow' : `${daysUntil} days`}
            </Badge>
          )}
        </div>

        {/* Location */}
        {conference.location && (
          <div className="flex items-center gap-1.5 text-sm text-[var(--text-muted)] mb-4">
            <MapPin className="w-4 h-4 shrink-0" />
            <span className="truncate">{conference.location}{conference.country && ` • ${conference.country}`}</span>
          </div>
        )}

        {/* Footer */}
        <div className="flex items-center justify-between pt-3 mt-auto border-t border-[var(--border-color)]">
          <Link to={`/conference/${conference.slug}`}>
            <Button variant="ghost" size="sm">
              View Details
            </Button>
          </Link>

          {conference.website && (
            <a 
              href={conference.website}
              target="_blank"
              rel="noopener noreferrer"
            >
              <Button variant="outline" size="sm" icon={ExternalLink} iconPosition="right">
                Website
              </Button>
            </a>
          )}
        </div>
      </Card>
    </motion.div>
  );
}

// Skeleton loader for conference cards
export function ConferenceCardSkeleton() {
  return (
    <Card>
      <div className="animate-pulse">
        <div className="h-5 w-24 bg-[var(--bg-tertiary)] rounded-full mb-3" />
        <div className="h-6 w-full bg-[var(--bg-tertiary)] rounded mb-2" />
        <div className="h-6 w-3/4 bg-[var(--bg-tertiary)] rounded mb-4" />
        <div className="h-4 w-full bg-[var(--bg-tertiary)] rounded mb-2" />
        <div className="h-4 w-2/3 bg-[var(--bg-tertiary)] rounded mb-4" />
        <div className="flex gap-2 mb-4">
          <div className="h-6 w-20 bg-[var(--bg-tertiary)] rounded-full" />
          <div className="h-6 w-16 bg-[var(--bg-tertiary)] rounded-full" />
        </div>
        <div className="flex justify-between pt-4 border-t border-[var(--border-color)]">
          <div className="h-8 w-24 bg-[var(--bg-tertiary)] rounded-lg" />
          <div className="h-8 w-20 bg-[var(--bg-tertiary)] rounded-lg" />
        </div>
      </div>
    </Card>
  );
}
