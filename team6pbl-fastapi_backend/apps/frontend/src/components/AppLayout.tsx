import { Building2 } from 'lucide-react';
import { NavLink, Outlet } from 'react-router-dom';

const navItems = [
  { to: '/', label: 'Overview' },
  { to: '/predict', label: 'Valuation' },
];

export function AppLayout() {
  return (
    <div className="min-h-screen bg-[#f6f7f3] text-[#17201b]">
      <header className="border-b border-black/10 bg-white">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-5 py-4">
          <div className="flex items-center gap-3">
            <div className="grid h-10 w-10 place-items-center rounded-lg bg-[#1f7a5a] text-white">
              <Building2 size={22} aria-hidden="true" />
            </div>
            <div>
              <p className="text-sm uppercase tracking-[0.18em] text-black/55">Estate AI</p>
              <h1 className="text-lg font-semibold">Valuation Platform</h1>
            </div>
          </div>
          <nav className="flex gap-2">
            {navItems.map((item) => (
              <NavLink
                key={item.to}
                to={item.to}
                className={({ isActive }) =>
                  `rounded-md px-3 py-2 text-sm font-medium transition ${
                    isActive ? 'bg-[#17201b] text-white' : 'text-black/65 hover:bg-black/5'
                  }`
                }
              >
                {item.label}
              </NavLink>
            ))}
          </nav>
        </div>
      </header>
      <main className="mx-auto max-w-6xl px-5 py-8">
        <Outlet />
      </main>
    </div>
  );
}
