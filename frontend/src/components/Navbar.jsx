import { useState, useEffect } from 'react';

export default function Navbar() {
  const [scrolled, setScrolled] = useState(false);
  const [mobileOpen, setMobileOpen] = useState(false);

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 40);
    window.addEventListener('scroll', onScroll);
    return () => window.removeEventListener('scroll', onScroll);
  }, []);

  const links = [
    { label: 'Home', href: '#hero' },
    { label: 'Topics', href: '#topics' },
    { label: 'How It Works', href: '#how-it-works' },
    { label: 'Features', href: '#features' },
    { label: 'FAQ', href: '#faq' },
  ];

  return (
    <nav
      id="main-nav"
      className={`fixed top-0 left-0 right-0 z-50 transition-all duration-500 backdrop-blur-md ${
        scrolled
          ? 'bg-surface-950/80 shadow-lg shadow-primary-900/20 py-3 border-b border-white/5'
          : 'bg-transparent py-5'
      }`}
    >
      <div className="max-w-7xl mx-auto px-6 flex items-center justify-between">
        {/* Logo (Left) */}
        <a href="#hero" className="flex items-center gap-3 group shrink-0" id="nav-logo">
          <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-primary-500 to-accent-500 flex items-center justify-center text-white font-bold text-lg shadow-lg shadow-primary-500/30 group-hover:shadow-primary-500/50 transition-shadow">
            π
          </div>
          <span className="text-xl font-bold font-heading tracking-tight">
            <span className="gradient-text">Aptitude</span>
            <span className="text-surface-200"> Bot</span>
          </span>
        </a>

        {/* Desktop Links (Center) */}
        <div className="hidden md:flex items-center justify-center gap-2 lg:gap-6 flex-1">
          {links.map((l) => (
            <a
              key={l.label}
              href={l.href}
              className="px-3 py-2 rounded-lg text-sm font-medium text-surface-200 hover:text-white hover:bg-white/5 transition-all duration-300"
            >
              {l.label}
            </a>
          ))}
        </div>

        {/* CTA (Right) */}
        <div className="hidden md:flex items-center justify-end shrink-0">
          <button
            onClick={() => {
              const dfMessenger = document.querySelector('df-messenger');
              if (dfMessenger) {
                const chatWrapper = dfMessenger.shadowRoot?.querySelector('df-messenger-chat');
                if (chatWrapper) chatWrapper.setAttribute('opened', 'true');
              }
            }}
            className="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-gradient-to-r from-primary-600 to-accent-600 text-white text-sm font-semibold shadow-lg shadow-primary-600/30 hover:shadow-primary-600/50 hover:scale-105 transition-all duration-300 cursor-pointer"
            id="nav-cta"
          >
            <span>💬</span> Start Chatting
          </button>
        </div>

        {/* Mobile Toggle */}
        <button
          id="nav-mobile-toggle"
          className="md:hidden flex flex-col gap-1.5 p-2"
          onClick={() => setMobileOpen(!mobileOpen)}
          aria-label="Toggle menu"
        >
          <span className={`w-6 h-0.5 bg-white transition-all duration-300 ${mobileOpen ? 'rotate-45 translate-y-2' : ''}`} />
          <span className={`w-6 h-0.5 bg-white transition-all duration-300 ${mobileOpen ? 'opacity-0' : ''}`} />
          <span className={`w-6 h-0.5 bg-white transition-all duration-300 ${mobileOpen ? '-rotate-45 -translate-y-2' : ''}`} />
        </button>
      </div>

      {/* Mobile Menu */}
      <div
        className={`md:hidden overflow-hidden transition-all duration-500 ${
          mobileOpen ? 'max-h-96 opacity-100' : 'max-h-0 opacity-0'
        }`}
      >
        <div className="glass mx-4 mt-3 rounded-2xl p-4 flex flex-col gap-1">
          {links.map((l) => (
            <a
              key={l.label}
              href={l.href}
              onClick={() => setMobileOpen(false)}
              className="px-4 py-3 rounded-xl text-sm font-medium text-surface-200 hover:text-white hover:bg-white/5 transition-all"
            >
              {l.label}
            </a>
          ))}
          <a
            href="#hero"
            onClick={() => setMobileOpen(false)}
            className="mt-2 px-5 py-3 rounded-xl bg-gradient-to-r from-primary-600 to-accent-600 text-white text-sm font-semibold text-center shadow-lg"
          >
            💬 Start Chatting
          </a>
        </div>
      </div>
    </nav>
  );
}
