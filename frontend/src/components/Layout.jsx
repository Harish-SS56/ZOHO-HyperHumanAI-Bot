import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { LayoutDashboard, UserCog, FileEdit, CheckSquare, LogOut, GitBranch, Brain } from 'lucide-react';

const NavItem = ({ to, icon: Icon, label }) => {
    const location = useLocation();
    const isActive = location.pathname === to;

    return (
        <Link
            to={to}
            className={`flex items-center gap-3 px-4 py-3 rounded-lg transition-colors ${isActive ? 'bg-primary text-white' : 'text-slate-400 hover:bg-white/5 hover:text-white'
                }`}
        >
            <Icon size={20} />
            <span className="font-medium">{label}</span>
        </Link>
    );
};

export const Layout = ({ children }) => {
    return (
        <div className="min-h-screen flex bg-background">
            {/* Sidebar */}
            <aside className="w-64 border-r border-white/10 p-4 flex flex-col">
                <div className="flex items-center gap-3 px-4 py-4 mb-8">
                    <div className="w-8 h-8 bg-gradient-to-br from-blue-500 to-purple-600 rounded-lg" />
                    <h1 className="text-xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-white to-slate-400">
                        HyperHuman
                    </h1>
                </div>

                <nav className="space-y-1 flex-1">
                    <NavItem to="/" icon={LayoutDashboard} label="Dashboard" />
                    <NavItem to="/persona" icon={UserCog} label="Persona" />
                    <NavItem to="/workflows" icon={GitBranch} label="Workflows" />
                    <NavItem to="/context" icon={Brain} label="Brain Context" />
                    <NavItem to="/drafts" icon={FileEdit} label="Drafts" />
                    <NavItem to="/tasks" icon={CheckSquare} label="Tasks" />
                </nav>

                <div className="pt-4 border-t border-white/10">
                    <button
                        onClick={() => {
                            localStorage.removeItem('widget_token');
                            window.location.reload();
                        }}
                        className="flex items-center gap-3 px-4 py-3 text-slate-400 hover:text-red-400 transition-colors w-full"
                    >
                        <LogOut size={20} />
                        <span className="font-medium">Logout</span>
                    </button>
                </div>
            </aside>

            {/* Main Content */}
            <main className="flex-1 p-8 overflow-y-auto">
                <div className="max-w-5xl mx-auto">
                    {children}
                </div>
            </main>
        </div>
    );
};
