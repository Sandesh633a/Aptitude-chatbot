export default function CTA() {
  const openChat = () => {
    const dfMessenger = document.querySelector('df-messenger');
    if (dfMessenger) {
      const chatWrapper = dfMessenger.shadowRoot?.querySelector('df-messenger-chat');
      if (chatWrapper) chatWrapper.setAttribute('opened', 'true');
    }
  };

  return (
    <section id="cta" className="relative py-24 bg-surface-950 overflow-hidden">
      {/* Decorative orbs */}
      <div className="orb orb-primary w-80 h-80 top-0 left-0 opacity-20" />
      <div className="orb orb-accent w-60 h-60 bottom-0 right-0 opacity-15" />

      <div className="relative z-10 max-w-5xl mx-auto px-6 text-center lg:pr-16">
        {/* Glowing card */}
        <div className="glass rounded-[2.5rem] p-12 sm:p-20 relative overflow-hidden transition-all duration-500 hover:shadow-[0_0_80px_rgba(99,102,241,0.2)] border border-white/10 group bg-gradient-to-br from-surface-900/90 to-primary-900/30">
          {/* Subtle bg glow inside card */}
          <div className="absolute inset-0 bg-gradient-to-r from-primary-600/10 to-accent-600/10 opacity-0 group-hover:opacity-100 transition-opacity duration-700" />
          
          <div className="relative z-10">
            <div className="text-6xl mb-8 animate-bounce-subtle">🚀</div>
            <h2 className="text-4xl sm:text-5xl lg:text-6xl font-extrabold font-heading mb-8 drop-shadow-xl">
              Ready to <span className="gradient-text">Ace Your Exams?</span>
            </h2>
            <p className="text-surface-100/90 text-lg sm:text-xl max-w-2xl mx-auto mb-12 leading-relaxed font-medium">
              Stop memorising blindly. Start understanding formulas with your AI-powered aptitude tutor.
              Ask anything, anytime.
            </p>

            <button
              onClick={openChat}
              className="group/btn inline-flex items-center justify-center gap-3 w-full sm:w-auto px-10 py-5 rounded-2xl bg-gradient-to-r from-primary-600 to-accent-600 text-white font-bold text-lg sm:text-xl shadow-xl shadow-primary-600/30 hover:shadow-[0_0_30px_rgba(99,102,241,0.6)] hover:-translate-y-1 transition-all duration-300 cursor-pointer border border-white/20"
              id="cta-main-btn"
            >
              <span className="text-2xl group-hover/btn:animate-bounce-subtle">💬</span>
              Launch Chatbot Now
            </button>

            <p className="mt-8 text-sm font-semibold tracking-wide text-surface-200/50 uppercase">
              No sign-up required · Completely free · Works on all devices
            </p>
          </div>
        </div>
      </div>
    </section>
  );
}
