const features = [
  {
    icon: '⚡',
    title: 'Instant Answers',
    desc: 'Get formulas and explanations in milliseconds. No searching through textbooks or scrolling through videos.',
    gradient: 'from-yellow-400 to-orange-500',
  },
  {
    icon: '🧠',
    title: 'Smart Context',
    desc: 'The AI remembers your conversation context to provide follow-up explanations and deeper insights.',
    gradient: 'from-primary-400 to-primary-600',
  },
  {
    icon: '🎓',
    title: 'Exam-Ready',
    desc: 'Formulas are presented in exam-friendly format with shortcut tricks used by top rankers.',
    gradient: 'from-emerald-400 to-teal-600',
  },
  {
    icon: '🔄',
    title: 'Interactive Quizzes',
    desc: 'Test your knowledge with topic-wise quizzes. Get instant feedback and track your progress.',
    gradient: 'from-pink-400 to-rose-600',
  },
  {
    icon: '🌐',
    title: '24/7 Available',
    desc: 'Study anytime, anywhere. Your AI tutor never sleeps and is always ready to help.',
    gradient: 'from-accent-400 to-blue-600',
  },
  {
    icon: '📱',
    title: 'Mobile Friendly',
    desc: 'Optimized for all devices. Practice on the go with a seamless mobile chat experience.',
    gradient: 'from-violet-400 to-purple-600',
  },
];

export default function Features() {
  return (
    <section id="features" className="relative py-24 bg-surface-950 overflow-hidden">
      {/* Decorative */}
      <div className="orb orb-accent w-96 h-96 -top-48 left-1/2 -translate-x-1/2 opacity-10" />

      <div className="relative z-10 max-w-7xl mx-auto px-6 pb-12">
        {/* Header */}
        <div className="text-center mb-20 flex flex-col items-center">
          <span className="inline-block px-5 py-2 rounded-full glass-light text-xs font-bold tracking-widest uppercase text-primary-300 mb-6 border border-primary-500/20 shadow-lg">
            Why Choose Us
          </span>
          <h2 className="text-4xl sm:text-5xl lg:text-6xl font-extrabold font-heading mb-6 drop-shadow-lg">
            Powerful <span className="gradient-text">Features</span>
          </h2>
          <p className="text-surface-200/80 max-w-xl mx-auto text-lg leading-relaxed">
            Everything you need to master aptitude, unified in one smooth intelligence layer
          </p>
        </div>

        {/* Features Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          {features.map((f, i) => (
            <div
              key={f.title}
              className="group glass rounded-[2rem] p-10 hover:bg-white/5 border border-white/5 hover:border-white/20 transition-all duration-500 hover:-translate-y-3 hover:shadow-[0_15px_40px_rgba(0,0,0,0.5)]"
              id={`feature-card-${i}`}
            >
              {/* Icon Container */}
              <div className={`inline-flex items-center justify-center w-16 h-16 rounded-2xl bg-gradient-to-br ${f.gradient} mb-8 text-3xl shadow-lg ring-1 ring-white/20 group-hover:scale-110 group-hover:rotate-6 transition-all duration-500`}>
                {f.icon}
              </div>

              {/* Content */}
              <h3 className="text-2xl font-bold font-heading text-white mb-4 group-hover:text-primary-300 transition-colors">
                {f.title}
              </h3>
              <p className="text-base text-surface-200/70 leading-relaxed font-medium">
                {f.desc}
              </p>

              {/* Hover accent line */}
              <div className={`h-1 w-0 group-hover:w-16 bg-gradient-to-r ${f.gradient} mt-8 rounded-full transition-all duration-700 ease-out`} />
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
