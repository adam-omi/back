import { ArrowRight, Database, LineChart, ServerCog } from 'lucide-react';
import { Link } from 'react-router-dom';

const capabilities = [
  { icon: Database, title: 'Market Data Ready', copy: 'PostgreSQL persistence and contracts prepared for real listing feeds.' },
  { icon: ServerCog, title: 'Service Oriented', copy: 'Spring Boot coordinates API, auth, validation, and ML-service orchestration.' },
  { icon: LineChart, title: 'Model Pipeline', copy: 'FastAPI loads ML dependencies and exposes a stable valuation endpoint.' },
];

export function HomePage() {
  return (
    <div className="space-y-8">
      <section className="grid gap-8 rounded-lg border border-black/10 bg-white p-8 md:grid-cols-[1.3fr_0.7fr]">
        <div className="space-y-5">
          <p className="text-sm font-semibold uppercase tracking-[0.2em] text-[#1f7a5a]">AI real estate intelligence</p>
          <h2 className="max-w-2xl text-4xl font-semibold leading-tight md:text-5xl">
            Property valuation pipeline for modern market teams
          </h2>
          <p className="max-w-2xl text-lg leading-8 text-black/65">
            A clean production scaffold with React, Spring Boot, FastAPI, PostgreSQL, Redis, RabbitMQ, Docker Compose, and Nginx wired together.
          </p>
          <Link
            to="/predict"
            className="inline-flex items-center gap-2 rounded-md bg-[#1f7a5a] px-4 py-3 font-semibold text-white hover:bg-[#196348]"
          >
            Run valuation <ArrowRight size={18} aria-hidden="true" />
          </Link>
        </div>
        <div className="grid content-center gap-3">
          <div className="rounded-lg bg-[#17201b] p-5 text-white">
            <p className="text-sm text-white/65">Example estimate</p>
            <p className="mt-2 text-4xl font-semibold">€412k</p>
            <p className="mt-3 text-sm text-white/70">Confidence 82% from property and image features</p>
          </div>
        </div>
      </section>

      <section className="grid gap-4 md:grid-cols-3">
        {capabilities.map((item) => (
          <article key={item.title} className="rounded-lg border border-black/10 bg-white p-5">
            <item.icon className="text-[#c5802b]" aria-hidden="true" />
            <h3 className="mt-4 text-lg font-semibold">{item.title}</h3>
            <p className="mt-2 leading-7 text-black/65">{item.copy}</p>
          </article>
        ))}
      </section>
    </div>
  );
}
