import { Link } from 'react-router-dom';
import { 
  Sparkles, 
  Twitter, 
  Github, 
  Linkedin,
  Heart,
  ExternalLink
} from 'lucide-react';

const footerLinks = {
  discover: [
    { label: 'Explore Conferences', href: '/explore' },
    { label: 'Trending Now', href: '/trending' },
    { label: 'By Field of Study', href: '/fields' },
    { label: 'Upcoming Deadlines', href: '/deadlines' },
  ],
  resources: [
    { label: 'How It Works', href: '/about' },
    { label: 'Submit a Conference', href: '/submit' },
    { label: 'Community', href: '/community' },
    { label: 'Blog', href: '/blog' },
  ],
  legal: [
    { label: 'Privacy Policy', href: '/privacy' },
    { label: 'Terms of Service', href: '/terms' },
    { label: 'Contact Us', href: '/contact' },
  ],
};

const socialLinks = [
  { icon: Twitter, href: 'https://twitter.com', label: 'Twitter' },
  { icon: Github, href: 'https://github.com', label: 'GitHub' },
  { icon: Linkedin, href: 'https://linkedin.com', label: 'LinkedIn' },
];

export default function Footer() {
  return (
    <footer className="border-t border-[var(--border-color)] bg-[var(--bg-secondary)]/50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10">
        <div className="grid grid-cols-2 md:grid-cols-4 gap-6 lg:gap-10">
          {/* Brand */}
          <div className="col-span-2 md:col-span-1">
            <Link to="/" className="flex items-center gap-2 mb-3">
              <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-indigo-500 via-purple-500 to-pink-500 flex items-center justify-center">
                <Sparkles className="w-4 h-4 text-white" />
              </div>
              <span className="text-lg font-bold gradient-text">
                ConferenceHub
              </span>
            </Link>
            <p className="text-[var(--text-muted)] text-sm mb-3 max-w-xs leading-relaxed">
              Discover academic conferences worldwide. Connect with researchers and advance your career.
            </p>
            <div className="flex gap-2">
              {socialLinks.map(({ icon: Icon, href, label }) => (
                <a
                  key={label}
                  href={href}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="w-8 h-8 rounded-lg bg-[var(--bg-tertiary)] flex items-center justify-center text-[var(--text-muted)] hover:text-[var(--accent-primary)] hover:bg-[var(--bg-glass)] transition-all duration-200"
                  aria-label={label}
                >
                  <Icon className="w-4 h-4" />
                </a>
              ))}
            </div>
          </div>

          {/* Discover Links */}
          <div>
            <h3 className="font-semibold text-sm text-[var(--text-primary)] mb-3">Discover</h3>
            <ul className="space-y-2">
              {footerLinks.discover.map(({ label, href }) => (
                <li key={label}>
                  <Link 
                    to={href}
                    className="text-sm text-[var(--text-muted)] hover:text-[var(--text-primary)] transition-colors"
                  >
                    {label}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          {/* Resources Links */}
          <div>
            <h3 className="font-semibold text-sm text-[var(--text-primary)] mb-3">Resources</h3>
            <ul className="space-y-2">
              {footerLinks.resources.map(({ label, href }) => (
                <li key={label}>
                  <Link 
                    to={href}
                    className="text-sm text-[var(--text-muted)] hover:text-[var(--text-primary)] transition-colors"
                  >
                    {label}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          {/* Legal Links */}
          <div>
            <h3 className="font-semibold text-sm text-[var(--text-primary)] mb-3">Legal</h3>
            <ul className="space-y-2">
              {footerLinks.legal.map(({ label, href }) => (
                <li key={label}>
                  <Link 
                    to={href}
                    className="text-sm text-[var(--text-muted)] hover:text-[var(--text-primary)] transition-colors"
                  >
                    {label}
                  </Link>
                </li>
              ))}
            </ul>
          </div>
        </div>

        {/* Bottom Bar */}
        <div className="mt-8 pt-6 border-t border-[var(--border-color)] flex flex-col sm:flex-row justify-between items-center gap-3">
          <p className="text-xs text-[var(--text-muted)] flex items-center gap-1">
            Made with <Heart className="w-3 h-3 text-red-400" /> for students worldwide
          </p>
          <p className="text-xs text-[var(--text-muted)]">
            © {new Date().getFullYear()} ConferenceHub. All rights reserved.
          </p>
        </div>
      </div>
    </footer>
  );
}
