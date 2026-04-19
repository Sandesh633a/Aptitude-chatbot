import { useState } from 'react';

const topics = [
  { icon: '💰', title: 'Profit & Loss', desc: 'Cost price, selling price, markup, discount formulas' },
  { icon: '⏱️', title: 'Time & Work', desc: 'Efficiency, combined work, pipes & cisterns' },
  { icon: '📊', title: 'Percentages', desc: 'Increase, decrease, successive percentage changes' },
  { icon: '🚂', title: 'Trains & Speed', desc: 'Relative speed, crossing platforms & bridges' },
  { icon: '🎲', title: 'Probability', desc: 'Basic, conditional, Bayes theorem applications' },
  { icon: '🔢', title: 'Number Systems', desc: 'Divisibility, remainders, LCM & HCF' },
  { icon: '📐', title: 'Geometry', desc: 'Area, perimeter, volume of shapes & solids' },
  { icon: '💹', title: 'Simple Interest', desc: 'SI formula, principal, rate, time calculations' },
  { icon: '📈', title: 'Compound Interest', desc: 'CI formula, half-yearly & quarterly compounding' },
  { icon: '⚖️', title: 'Ratio & Proportion', desc: 'Ratios, proportions, partnerships, mixtures' },
  { icon: '🏃', title: 'Speed & Distance', desc: 'Average speed, boats & streams, races' },
  { icon: '🔤', title: 'Permutations', desc: 'nPr, arrangements, circular permutations' },
  { icon: '🎯', title: 'Combinations', desc: 'nCr, selection problems, committee formation' },
  { icon: '📉', title: 'Averages', desc: 'Weighted average, running average, median' },
  { icon: '🧮', title: 'Algebra', desc: 'Linear equations, quadratic equations, inequalities' },
  { icon: '🔁', title: 'Surds & Indices', desc: 'Laws of indices, rationalisation, simplification' },
  { icon: '⏰', title: 'Clocks', desc: 'Angle between hands, time gained/lost' },
  { icon: '📅', title: 'Calendars', desc: 'Odd days, leap years, day of the week' },
  { icon: '🪞', title: 'Mensuration', desc: '2D & 3D shapes, surface area, volume' },
  { icon: '🃏', title: 'Playing Cards', desc: 'Card probabilities, combinations from decks' },
  { icon: '💱', title: 'Partnerships', desc: 'Capital-time based profit sharing, sleeping partners' },
  { icon: '🏦', title: 'Banking', desc: 'EMI calculations, installments, true discount' },
  { icon: '📏', title: 'Trigonometry', desc: 'Basic ratios, heights & distances' },
  { icon: '🧊', title: 'Coordinate Geometry', desc: 'Distance, section, midpoint formulas' },
  { icon: '🔄', title: 'Series & Sequences', desc: 'AP, GP, HP, sum formulas, pattern recognition' },
  { icon: '🎰', title: 'Data Interpretation', desc: 'Pie charts, bar graphs, tables, caselets' },
  { icon: '🧩', title: 'Mixtures & Alligation', desc: 'Allegation rule, replacement formulas' },
  { icon: '💧', title: 'Pipes & Cisterns', desc: 'Filling & emptying rates, multiple pipes' },
  { icon: '🧲', title: 'Ages', desc: 'Linear equation-based age problems' },
  { icon: '🏗️', title: 'Work & Wages', desc: 'Wage distribution, man-days, efficiency ratios' },
  { icon: '📦', title: 'Set Theory', desc: 'Union, intersection, Venn diagrams, de Morgan laws' },
  { icon: '🔐', title: 'Logarithms', desc: 'Log rules, change of base, natural logs' },
];

export default function Topics() {
  const [showAll, setShowAll] = useState(false);
  const displayed = showAll ? topics : topics.slice(0, 12);

  return (
    <section id="topics" className="relative py-24 bg-surface-950 overflow-hidden">
      {/* Decorative */}
      <div className="orb orb-primary w-80 h-80 -top-40 right-0 opacity-20" />
      <div className="orb orb-accent w-60 h-60 bottom-0 -left-20 opacity-15" />

      <div className="relative z-10 max-w-7xl mx-auto px-6 pb-10">
        {/* Section Header */}
        <div className="text-center mb-20 flex flex-col items-center">
          <span className="inline-block px-5 py-2 rounded-full glass-light text-xs font-bold tracking-widest uppercase text-primary-300 mb-6 border border-primary-500/20 shadow-lg">
            Comprehensive Coverage
          </span>
          <h2 className="text-4xl sm:text-5xl lg:text-6xl font-extrabold font-heading mb-6 drop-shadow-lg">
            <span className="gradient-text">32 Aptitude Topics</span>
          </h2>
          <p className="text-surface-200/80 max-w-2xl mx-auto text-lg leading-relaxed">
            From basic arithmetic to advanced probability — every formula you need, explained conversationally. Let the AI guide your prep.
          </p>
        </div>

        {/* Topics Grid - Adjusted right margin to prevent messenger overlap issues on larger screens */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6 pr-0 xl:pr-10">
          {displayed.map((topic, i) => (
            <div
              key={topic.title}
              className="group glass rounded-[20px] p-6 hover:bg-primary-600/10 hover:border-primary-500/40 transition-all duration-300 cursor-pointer hover:-translate-y-2 hover:shadow-[0_8px_30px_rgba(99,102,241,0.15)] border border-white/5"
              style={{ animationDelay: `${i * 50}ms` }}
              id={`topic-card-${i}`}
            >
              <div className="flex items-start gap-4">
                <span className="text-3xl group-hover:scale-110 group-hover:rotate-6 transition-transform duration-300 flex-shrink-0">
                  {topic.icon}
                </span>
                <div className="min-w-0">
                  <h3 className="font-bold text-white text-base leading-tight mb-2 group-hover:text-primary-300 transition-colors">
                    {topic.title}
                  </h3>
                  <p className="text-sm text-surface-200/70 leading-relaxed line-clamp-2 pb-1">
                    {topic.desc}
                  </p>
                </div>
              </div>
            </div>
          ))}
        </div>

        {/* Show More / Less */}
        {topics.length > 12 && (
          <div className="text-center mt-10">
            <button
              onClick={() => setShowAll(!showAll)}
              className="px-8 py-3 rounded-xl glass-light text-sm font-semibold text-primary-300 hover:bg-primary-600/10 hover:text-white transition-all duration-300 cursor-pointer"
              id="topics-toggle-btn"
            >
              {showAll ? '← Show Less' : `Show All ${topics.length} Topics →`}
            </button>
          </div>
        )}
      </div>
    </section>
  );
}
