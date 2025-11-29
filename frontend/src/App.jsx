import React from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { Layout } from './components/Layout';
import Dashboard from './pages/Dashboard';
import Persona from './pages/Persona';
import Drafts from './pages/Drafts';
import Tasks from './pages/Tasks';

import Workflows from './pages/Workflows';
import Context from './pages/Context';

// Simple Login for Demo
const Login = () => {
    const handleLogin = () => {
        localStorage.setItem('widget_token', 'secret');
        window.location.reload();
    };

    return (
        <div className="min-h-screen flex items-center justify-center bg-background">
            <div className="bg-surface p-8 rounded-xl border border-white/10 shadow-2xl max-w-md w-full text-center">
                <h1 className="text-3xl font-bold mb-2">HyperHuman AI</h1>
                <p className="text-slate-400 mb-8">Sign in to manage your digital clone</p>
                <button
                    onClick={handleLogin}
                    className="w-full bg-primary hover:bg-blue-600 text-white py-3 rounded-lg font-medium transition-colors"
                >
                    Enter Dashboard
                </button>
            </div>
        </div>
    );
};

function App() {
    const isAuthenticated = !!localStorage.getItem('widget_token');

    if (!isAuthenticated) {
        return <Login />;
    }

    return (
        <BrowserRouter>
            <Layout>
                <Routes>
                    <Route path="/" element={<Dashboard />} />
                    <Route path="/persona" element={<Persona />} />
                    <Route path="/drafts" element={<Drafts />} />
                    <Route path="/tasks" element={<Tasks />} />
                    <Route path="/workflows" element={<Workflows />} />
                    <Route path="/context" element={<Context />} />
                    <Route path="*" element={<Navigate to="/" />} />
                </Routes>
            </Layout>
        </BrowserRouter>
    );
}

export default App;
