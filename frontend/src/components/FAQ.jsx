import { useState } from 'react';

const faqs = [
  {
    q: 'What topics does the chatbot cover?',
    a: 'The chatbot covers 32+ aptitude topics including Profit & Loss, Time & Work, Percentages, Probability, Number Systems, Geometry, Simple & Compound Interest, Permutations & Combinations, Averages, Speed & Distance, and many more.',
  },
  {
    q: 'Is the chatbot free to use?',
    a: 'Yes! The chatbot is completely free. You can ask unlimited questions across all 32 topics without any restrictions or sign-up requirements.',
  },
  {
    q: 'Can it solve problems step-by-step?',
    a: 'Absolutely. Just ask the chatbot to solve a specific problem and it will walk you through the solution step-by-step, explaining which formula to use and why.',
  },
  {
    q: 'Which exams is this useful for?',
    a: 'The formulas and concepts are relevant for competitive exams like CAT, GATE, GRE, GMAT, SSC, Banking (IBPS/SBI), Railways, and campus placement aptitude rounds.',
  },
  {
    q: 'How do I start using the chatbot?',
    a: 'Simply click the chat icon in the bottom-right corner of the screen, or press the "Start Learning Now" button on the homepage. The chatbot will greet you and you can start asking questions immediately.',
  },
  {
    q: 'Can I take quizzes to test my knowledge?',
    a: 'Yes! Ask the chatbot for a quiz on any topic, e.g., "Give me a quiz on percentages." It will present multiple-choice questions and give you instant feedback.',
  },
];

export default function FAQ() {
  const [open, setOpen] = useState(null);

  return (
    <section id="faq" className="relative py-24 bg-surface-900 overflow-hidden">
      {/* Decorative line */}
      <div className="absolute top-0 left-0 right-0 h-px bg-gradient-to-r from-transparent via-primary-500/30 to-transparent" />

      <div className="relative z-10 max-w-4xl mx-auto px-6">
        {/* Header */}
        <div className="text-center mb-16 flex flex-col items-center">
          <span className="inline-block px-5 py-2 rounded-full glass-light text-xs font-bold tracking-widest uppercase text-accent-400 mb-6 border border-accent-400/20 shadow-lg">
            Got Questions?
          </span>
          <h2 className="text-4xl sm:text-5xl font-extrabold font-heading mb-6 max-w-2xl">
            Frequently Asked <span className="gradient-text">Questions</span>
          </h2>
          <p className="text-surface-200/80 text-lg max-w-xl text-center mb-8">
            Everything you need to know about navigating the Aptitude chatbot seamlessly.
          </p>
        </div>

        {/* FAQ Items */}
        <div className="flex flex-col gap-5 w-full">
          {faqs.map((faq, i) => {
            const isOpen = open === i;
            return (
              <div
                key={i}
                className={`glass rounded-2xl overflow-hidden transition-all duration-300 border ${
                  isOpen ? 'border-primary-500/50 shadow-[0_0_20px_rgba(99,102,241,0.15)] bg-primary-900/10' : 'border-white/5 hover:border-white/10 hover:bg-white/5'
                }`}
                id={`faq-item-${i}`}
              >
                <button
                  className="w-full flex items-center justify-between px-6 py-6 text-left cursor-pointer group"
                  onClick={() => setOpen(isOpen ? null : i)}
                  aria-expanded={isOpen}
                >
                  <span className="font-semibold text-white text-base sm:text-lg pr-4 group-hover:text-primary-300 transition-colors">
                    {faq.q}
                  </span>
                  <span
                    className={`flex-shrink-0 w-10 h-10 rounded-full ${isOpen ? 'bg-primary-600 text-white' : 'glass-light text-primary-300'} flex items-center justify-center transition-all duration-300 ${
                      isOpen ? 'rotate-45' : ''
                    } shadow-md`}
                  >
                    ＋
                  </span>
                </button>
                <div
                  className={`overflow-hidden transition-all duration-500 ease-in-out ${
                    isOpen ? 'max-h-96 opacity-100' : 'max-h-0 opacity-0'
                  }`}
                >
                  <p className="px-6 pb-6 text-base text-surface-200/80 leading-relaxed max-w-3xl">
                    {faq.a}
                  </p>
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </section>
  );
}
