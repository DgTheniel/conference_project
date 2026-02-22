import { motion } from 'framer-motion';
import { cn } from '@/lib/utils';

export default function Card({
  children,
  className,
  hover = true,
  glow = false,
  padding = true,
  ...props
}) {
  return (
    <motion.div
      whileHover={hover ? { y: -4, scale: 1.01 } : {}}
      transition={{ duration: 0.2 }}
      className={cn(
        'glass-card overflow-hidden',
        glow && 'glow-hover',
        padding && 'p-6',
        className
      )}
      {...props}
    >
      {children}
    </motion.div>
  );
}

// Card with image header
export function CardWithImage({
  image,
  imageAlt,
  children,
  className,
  imageClassName,
  ...props
}) {
  return (
    <Card className={cn('p-0', className)} padding={false} {...props}>
      <div className={cn('relative h-48 overflow-hidden', imageClassName)}>
        {image ? (
          <img 
            src={image} 
            alt={imageAlt || ''} 
            className="w-full h-full object-cover"
          />
        ) : (
          <div className="w-full h-full bg-gradient-to-br from-indigo-500/20 via-purple-500/20 to-pink-500/20" />
        )}
        <div className="absolute inset-0 bg-gradient-to-t from-[var(--bg-primary)] to-transparent" />
      </div>
      <div className="p-6 -mt-8 relative">
        {children}
      </div>
    </Card>
  );
}

// Stats card
export function StatsCard({ icon: Icon, label, value, trend, className }) {
  return (
    <Card className={cn('flex items-center gap-4', className)}>
      <div className="p-3 rounded-xl bg-gradient-to-br from-indigo-500/10 to-purple-500/10">
        <Icon className="w-6 h-6 text-indigo-400" />
      </div>
      <div>
        <p className="text-[var(--text-muted)] text-sm">{label}</p>
        <p className="text-2xl font-bold text-[var(--text-primary)]">{value}</p>
        {trend && (
          <p className={cn(
            'text-xs',
            trend > 0 ? 'text-emerald-400' : 'text-red-400'
          )}>
            {trend > 0 ? '+' : ''}{trend}%
          </p>
        )}
      </div>
    </Card>
  );
}
