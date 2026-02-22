import { forwardRef } from 'react';
import { Search } from 'lucide-react';
import { cn } from '@/lib/utils';

const Input = forwardRef(({ 
  className, 
  type = 'text',
  icon: Icon,
  error,
  ...props 
}, ref) => {
  return (
    <div className="relative w-full">
      {Icon && (
        <Icon className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-[var(--text-muted)]" />
      )}
      <input
        ref={ref}
        type={type}
        className={cn(
          'w-full bg-[var(--bg-tertiary)] text-[var(--text-primary)]',
          'border border-[var(--border-color)] rounded-xl',
          'px-4 py-3 text-base',
          'placeholder:text-[var(--text-muted)]',
          'focus:outline-none focus:border-[var(--accent-primary)] focus:ring-2 focus:ring-[var(--accent-primary)]/20',
          'transition-all duration-200',
          Icon && 'pl-12',
          error && 'border-red-500 focus:border-red-500 focus:ring-red-500/20',
          className
        )}
        {...props}
      />
      {error && (
        <p className="mt-1.5 text-sm text-red-400">{error}</p>
      )}
    </div>
  );
});

Input.displayName = 'Input';

// Search Input with animations
export const SearchInput = forwardRef(({ className, ...props }, ref) => {
  return (
    <Input
      ref={ref}
      type="search"
      icon={Search}
      placeholder="Search conferences, topics, locations..."
      className={cn(
        'bg-[var(--bg-glass)] backdrop-blur-lg',
        'border-[var(--border-color)]',
        'text-lg py-4 pl-14 pr-6',
        'rounded-2xl',
        className
      )}
      {...props}
    />
  );
});

SearchInput.displayName = 'SearchInput';

export default Input;
