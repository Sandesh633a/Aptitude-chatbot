export default function Footer() {
  const year = new Date().getFullYear();

  const topicLinks = [
    'Profit & Loss', 'Time & Work', 'Percentages', 'Probability',
    'Speed & Distance', 'Permutations',
  ];

  const resourceLinks = [
    { label: 'Formulas List', href: '#topics' },
    { label: 'How It Works', href: '#how-it-works' },
    { label: 'FAQ', href: '#faq' },
    { label: 'Start Chatbot', href: '#hero' },
  ];

  return (
    <footer id="footer" className="relative bg-surface-950 pt-20 pb-12 overflow-hidden border-t border-white/10">
      <div className="max-w-7xl mx-auto px-6 pr-6 lg:pr-24">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-12 mb-12">
          {/* Brand */}
          <div>
            <div className="flex items-center gap-3 mb-4">
              <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-primary-500 to-accent-500 flex items-center justify-center text-white font-bold text-lg shadow-lg shadow-primary-500/30">
                π
              </div>
              <span className="text-xl font-bold font-heading">
                <span className="gradient-text">Aptitude</span>
                <span className="text-surface-200"> Bot</span>
              </span>
            </div>
            <p className="text-sm text-surface-200/50 leading-relaxed max-w-xs">
              AI-powered chatbot to learn, practice, and master aptitude formulas for competitive exams.
              Built with Google Dialogflow.
            </p>
          </div>

          {/* Quick Topics */}
          <div>
            <h4 className="font-bold font-heading text-white mb-4 text-sm uppercase tracking-wider">Popular Topics</h4>
            <ul className="flex flex-col gap-2">
              {topicLinks.map((t) => (
                <li key={t}>
                  <a href="#topics" className="text-sm text-surface-200/50 hover:text-primary-300 transition-colors">
                    {t}
                  </a>
                </li>
              ))}
            </ul>
          </div>

          {/* Resources */}
          <div>
            <h4 className="font-bold font-heading text-white mb-4 text-sm uppercase tracking-wider">Resources</h4>
            <ul className="flex flex-col gap-2">
              {resourceLinks.map((l) => (
                <li key={l.label}>
                  <a href={l.href} className="text-sm text-surface-200/50 hover:text-primary-300 transition-colors">
                    {l.label}
                  </a>
                </li>
              ))}
            </ul>
          </div>
        </div>

        {/* Divider */}
        <div className="h-px bg-surface-800 mb-8" />

        {/* Bottom Bar */}
        <div className="flex flex-col sm:flex-row items-center justify-between gap-4">
          <p className="text-xs text-surface-200/40">
            © {year} Aptitude Formulas Chatbot. All rights reserved.
          </p>
          <div className="flex items-center gap-2 text-xs text-surface-200/40">
            <span>Built with</span>
            <span className="text-red-400">❤</span>
            <span>& Google Dialogflow</span>
          </div>
        </div>
      </div>
    </footer>
  );
}
