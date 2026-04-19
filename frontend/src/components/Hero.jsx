import bgImage from '../assets/bgimage.jpeg';

export default function Hero() {
  return (
    <section
      id="hero"
      className="relative min-h-screen flex items-center justify-center overflow-hidden hero-bg-overlay"
      style={{
        backgroundImage: `url(${bgImage})`,
        backgroundSize: 'cover',
        backgroundPosition: 'center',
        backgroundAttachment: 'fixed',
      }}
    >
      {/* Decorative Orbs */}
      <div className="orb orb-primary w-96 h-96 -top-32 -left-32 animate-float" />
      <div className="orb orb-accent w-72 h-72 bottom-20 right-10 animate-float delay-300" />
      <div className="orb orb-warm w-48 h-48 top-1/3 right-1/4 animate-float delay-600" />

      {/* Content */}
      <div className="relative z-10 max-w-5xl mx-auto px-6 pt-20 pb-10 text-center flex flex-col items-center justify-center min-h-screen">
        {/* Badge */}
        <div className="inline-flex items-center gap-2 px-5 py-2 rounded-full glass border border-white/10 mb-8 animate-slide-up shadow-lg">
          <span className="w-2.5 h-2.5 rounded-full bg-green-400 animate-pulse shadow-[0_0_8px_rgba(74,222,128,0.8)]" />
          <span className="text-sm font-semibold text-white tracking-wide">AI-Powered Aptitude Assistant</span>
        </div>

        {/* Heading */}
        <h1 className="text-5xl sm:text-6xl lg:text-7xl font-extrabold font-heading leading-tight mb-8 animate-slide-up delay-100 drop-shadow-2xl">
          Master Every
          <br />
          <span className="gradient-text">Aptitude Formula</span>
          <br />
          <span className="text-white">Instantly</span>
        </h1>

        {/* Subtitle */}
        <p className="text-lg sm:text-xl text-surface-100 max-w-2xl mx-auto mb-12 animate-slide-up delay-200 leading-relaxed font-medium drop-shadow-md">
          Your personal AI tutor covering <strong className="text-primary-300">32+ aptitude topics</strong> — from
          Profit &amp; Loss to Probability. Ask any formula, get instant explanations, and ace your exams.
        </p>

        {/* CTA Buttons */}
        <div className="flex flex-col sm:flex-row items-center justify-center gap-5 animate-slide-up delay-300 w-full px-4">
          <button
            onClick={() => {
              const dfMessenger = document.querySelector('df-messenger');
              if (dfMessenger) {
                const chatWrapper = dfMessenger.shadowRoot?.querySelector('df-messenger-chat');
                if (chatWrapper) chatWrapper.setAttribute('opened', 'true');
              }
            }}
            className="w-full sm:w-auto group px-8 py-4 rounded-2xl bg-gradient-to-r from-primary-600 to-accent-600 text-white font-bold text-lg shadow-xl shadow-primary-600/30 hover:shadow-primary-600/60 hover:-translate-y-1 transition-all duration-300 cursor-pointer flex items-center justify-center gap-3 border border-white/10"
            id="hero-cta-primary"
          >
            <span className="text-2xl group-hover:animate-bounce-subtle">💬</span>
            Start Learning Now
          </button>

          <a
            href="#topics"
            className="w-full sm:w-auto px-8 py-4 rounded-2xl glass-light text-white font-semibold text-lg hover:bg-white/10 hover:-translate-y-1 transition-all duration-300 flex items-center justify-center gap-3 border border-white/10"
            id="hero-cta-secondary"
          >
            <span className="text-2xl">📐</span>
            Explore Topics
          </a>
        </div>

        {/* Stats */}
        <div className="grid grid-cols-3 gap-6 max-w-xl mx-auto mt-20 animate-slide-up delay-500 xl:pr-10">
          {[
            { value: '32+', label: 'Topics Covered' },
            { value: '200+', label: 'Formula Explanations' },
            { value: '24/7', label: 'AI Availability' },
          ].map((stat) => (
            <div key={stat.label} className="text-center p-4 rounded-2xl glass-light hover:bg-white/5 transition-colors border border-white/5">
              <div className="text-3xl sm:text-5xl font-extrabold font-heading gradient-text mb-2 drop-shadow-md">{stat.value}</div>
              <div className="text-sm font-medium text-surface-200 uppercase tracking-wider">{stat.label}</div>
            </div>
          ))}
        </div>
      </div>

      {/* Scroll indicator */}
      <div className="absolute bottom-10 left-1/2 -translate-x-1/2 z-10 flex flex-col items-center gap-3 animate-bounce-subtle pointer-events-none">
        <span className="text-xs font-semibold text-white tracking-[0.3em] uppercase drop-shadow-md">Scroll</span>
        <div className="w-6 h-10 rounded-full border-2 border-white/30 flex items-start justify-center p-1.5 shadow-lg bg-black/20">
          <div className="w-1.5 h-3 rounded-full bg-primary-400 animate-pulse shadow-[0_0_8px_rgba(99,102,241,0.8)]" />
        </div>
      </div>
    </section>
  );
}
