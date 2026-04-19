const steps = [
  {
    num: '01',
    icon: '💬',
    title: 'Ask a Question',
    desc: 'Type any aptitude topic, formula name, or problem. The chatbot understands natural language queries.',
    color: 'from-primary-500 to-primary-700',
    glow: 'shadow-primary-500/30',
  },
  {
    num: '02',
    icon: '🤖',
    title: 'AI Processes',
    desc: "Our Dialogflow-powered AI identifies the topic, retrieves the relevant formulas, and prepares a clear explanation.",
    color: 'from-accent-500 to-accent-600',
    glow: 'shadow-accent-500/30',
  },
  {
    num: '03',
    icon: '📝',
    title: 'Get Formulas & Tips',
    desc: "Receive step-by-step formula breakdowns, quick tips, and memory shortcuts tailored to your query.",
    color: 'from-purple-500 to-pink-500',
    glow: 'shadow-purple-500/30',
  },
  {
    num: '04',
    icon: '🏆',
    title: 'Practice & Master',
    desc: 'Take quick quizzes, get practice problems, and track your understanding across all 32 topics.',
    color: 'from-amber-500 to-orange-500',
    glow: 'shadow-amber-500/30',
  },
];

export default function HowItWorks() {
  return (
    <section id="how-it-works" className="relative py-24 bg-surface-900 overflow-hidden">
      {/* Decorative line */}
      <div className="absolute top-0 left-0 right-0 h-px bg-gradient-to-r from-transparent via-primary-500/30 to-transparent" />
      <div className="absolute bottom-0 left-0 right-0 h-px bg-gradient-to-r from-transparent via-primary-500/30 to-transparent" />

      <div className="relative z-10 max-w-7xl mx-auto px-6 py-10">
        {/* Header */}
        <div className="text-center mb-24 flex flex-col items-center">
          <span className="inline-block px-5 py-2 rounded-full glass-light text-xs font-bold tracking-widest uppercase text-accent-400 mb-6 border border-accent-400/20 shadow-lg">
            Simple Process
          </span>
          <h2 className="text-4xl sm:text-5xl lg:text-6xl font-extrabold font-heading mb-6 drop-shadow-lg">
            How It <span className="gradient-text">Works</span>
          </h2>
          <p className="text-surface-200/80 max-w-2xl mx-auto text-lg leading-relaxed">
            Four simple steps to mastering structured aptitude formulas through natural conversation
          </p>
        </div>

        {/* Steps */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 lg:gap-10 pr-0 xl:pr-10">
          {steps.map((step, i) => (
            <div key={step.num} className="relative group" id={`step-${step.num}`}>
              {/* Connector line for desktop */}
              {i < steps.length - 1 && (
                <div className="hidden lg:block absolute top-12 left-[calc(50%+48px)] w-[calc(100%-48px)] h-0.5 bg-gradient-to-r from-primary-500/20 via-primary-500/40 to-transparent" />
              )}

              <div className="glass rounded-[2rem] p-10 text-center hover:bg-primary-600/10 hover:border-primary-500/30 transition-all duration-500 hover:-translate-y-3 shadow-lg hover:shadow-[0_10px_40px_rgba(99,102,241,0.2)] border border-white/5 h-full flex flex-col items-center">
                {/* Number badge */}
                <div className="inline-flex items-center justify-center w-12 h-12 rounded-2xl bg-gradient-to-br mb-6 text-lg font-extrabold text-white shadow-xl transition-transform duration-300 group-hover:scale-110"
                  style={{ backgroundImage: `linear-gradient(to bottom right, var(--tw-gradient-stops))` }}
                >
                  <div className={`w-full h-full rounded-2xl bg-gradient-to-br ${step.color} flex items-center justify-center ${step.glow} shadow-xl`}>
                    {step.num}
                  </div>
                </div>

                {/* Icon */}
                <div className="text-5xl mb-4 group-hover:scale-110 transition-transform duration-300">
                  {step.icon}
                </div>

                {/* Content */}
                <h3 className="text-2xl font-bold font-heading text-white mb-4 group-hover:text-primary-300 transition-colors">{step.title}</h3>
                <p className="text-base text-surface-200/70 leading-relaxed flex-1">{step.desc}</p>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
