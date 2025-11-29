import React, { useEffect, useState } from 'react';
import { Card } from '../components/ui';
import api from '../api/client';
import { BarChart3, MessageSquare, CheckCircle2 } from 'lucide-react';

const StatCard = ({ title, value, icon: Icon, color }) => (
    <Card className="flex items-center gap-4">
        <div className={`p-3 rounded-lg ${color}`}>
            <Icon size={24} className="text-white" />
        </div>
        <div>
            <p className="text-slate-400 text-sm font-medium">{title}</p>
            <h3 className="text-2xl font-bold">{value}</h3>
        </div>
    </Card>
);

export default function Dashboard() {
    const [stats, setStats] = useState({ drafts: 0, tasks: 0 });
    const userId = "1001"; // Hardcoded for demo, normally from auth context

    useEffect(() => {
        const fetchData = async () => {
            try {
                const [draftsRes, tasksRes] = await Promise.all([
                    api.get(`/${userId}/drafts`),
                    api.get(`/${userId}/tasks`)
                ]);
                setStats({
                    drafts: draftsRes.data.length,
                    tasks: tasksRes.data.length
                });
            } catch (error) {
                console.error("Failed to fetch stats", error);
            }
        };
        fetchData();
    }, []);

    return (
        <div className="space-y-8">
            <div>
                <h2 className="text-3xl font-bold">Overview</h2>
                <p className="text-slate-400 mt-2">Welcome back to your digital command center.</p>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                <StatCard
                    title="Pending Drafts"
                    value={stats.drafts}
                    icon={MessageSquare}
                    color="bg-blue-500"
                />
                <StatCard
                    title="Open Tasks"
                    value={stats.tasks}
                    icon={CheckCircle2}
                    color="bg-purple-500"
                />
                <StatCard
                    title="Activity Score"
                    value="98%"
                    icon={BarChart3}
                    color="bg-green-500"
                />
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <Card>
                    <h3 className="text-lg font-bold mb-4">Recent Activity</h3>
                    <div className="space-y-4">
                        <div className="flex items-center gap-3 text-sm text-slate-400">
                            <div className="w-2 h-2 rounded-full bg-blue-500" />
                            Auto-replied to @sarah regarding "Q3 Report"
                        </div>
                        <div className="flex items-center gap-3 text-sm text-slate-400">
                            <div className="w-2 h-2 rounded-full bg-purple-500" />
                            Created task: "Review marketing deck"
                        </div>
                        <div className="flex items-center gap-3 text-sm text-slate-400">
                            <div className="w-2 h-2 rounded-full bg-yellow-500" />
                            Draft created for @boss (Urgent)
                        </div>
                    </div>
                </Card>

                <Card className="bg-gradient-to-br from-blue-600 to-purple-700 border-none">
                    <h3 className="text-lg font-bold mb-2">System Status</h3>
                    <p className="text-blue-100 mb-6">Your digital clone is active and processing messages.</p>
                    <div className="flex items-center gap-2">
                        <div className="w-3 h-3 bg-green-400 rounded-full animate-pulse" />
                        <span className="font-medium">Online</span>
                    </div>
                </Card>
            </div>
        </div>
    );
}
