import React from 'react';
import { Card } from '../components/ui';
import { Brain, Database, User } from 'lucide-react';

export default function Context() {
    // This would ideally fetch real memory/context data from a new API endpoint
    // For now, we mock it to show the UI structure requested
    const mockContext = {
        entities: {
            people: ["@sarah", "@boss"],
            tasks: ["#123", "#456"]
        },
        facts: [
            "User prefers concise updates.",
            "Project Alpha deadline is Friday."
        ],
        last_analysis: {
            urgency: "HIGH",
            sentiment: "NEUTRAL",
            intent: "update"
        }
    };

    return (
        <div className="space-y-6">
            <div>
                <h2 className="text-3xl font-bold">Brain Context</h2>
                <p className="text-slate-400 mt-2">Peek into your digital clone's memory and understanding.</p>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                <Card className="bg-white/5 border-white/10 backdrop-blur-lg">
                    <div className="flex items-center gap-3 mb-4 text-blue-400">
                        <Brain size={24} />
                        <h3 className="font-bold text-lg">Real-time Analysis</h3>
                    </div>
                    <div className="space-y-3">
                        <div className="flex justify-between border-b border-white/10 pb-2">
                            <span className="text-slate-400">Last Urgency</span>
                            <span className="text-red-400 font-mono">{mockContext.last_analysis.urgency}</span>
                        </div>
                        <div className="flex justify-between border-b border-white/10 pb-2">
                            <span className="text-slate-400">Last Sentiment</span>
                            <span className="text-yellow-400 font-mono">{mockContext.last_analysis.sentiment}</span>
                        </div>
                        <div className="flex justify-between border-b border-white/10 pb-2">
                            <span className="text-slate-400">Last Intent</span>
                            <span className="text-green-400 font-mono">{mockContext.last_analysis.intent}</span>
                        </div>
                    </div>
                </Card>

                <Card className="bg-white/5 border-white/10 backdrop-blur-lg">
                    <div className="flex items-center gap-3 mb-4 text-purple-400">
                        <User size={24} />
                        <h3 className="font-bold text-lg">Extracted Entities</h3>
                    </div>
                    <div className="space-y-4">
                        <div>
                            <h4 className="text-sm font-medium text-slate-500 mb-2">People</h4>
                            <div className="flex gap-2 flex-wrap">
                                {mockContext.entities.people.map(p => (
                                    <span key={p} className="px-2 py-1 bg-purple-500/20 text-purple-300 rounded text-sm">{p}</span>
                                ))}
                            </div>
                        </div>
                        <div>
                            <h4 className="text-sm font-medium text-slate-500 mb-2">Tasks</h4>
                            <div className="flex gap-2 flex-wrap">
                                {mockContext.entities.tasks.map(t => (
                                    <span key={t} className="px-2 py-1 bg-blue-500/20 text-blue-300 rounded text-sm">{t}</span>
                                ))}
                            </div>
                        </div>
                    </div>
                </Card>

                <Card className="md:col-span-2 bg-white/5 border-white/10 backdrop-blur-lg">
                    <div className="flex items-center gap-3 mb-4 text-green-400">
                        <Database size={24} />
                        <h3 className="font-bold text-lg">Memory Facts</h3>
                    </div>
                    <div className="space-y-2">
                        {mockContext.facts.map((fact, i) => (
                            <div key={i} className="p-3 bg-black/20 rounded-lg text-slate-300 border-l-2 border-green-500">
                                {fact}
                            </div>
                        ))}
                    </div>
                </Card>
            </div>
        </div>
    );
}
