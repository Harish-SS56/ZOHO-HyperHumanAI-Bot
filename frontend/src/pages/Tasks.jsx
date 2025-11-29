import React, { useEffect, useState } from 'react';
import { Card, Button, Badge } from '../components/ui';
import api from '../api/client';
import { Check, Calendar } from 'lucide-react';

export default function Tasks() {
    const userId = "1001";
    const [tasks, setTasks] = useState([]);

    const fetchTasks = () => {
        api.get(`/${userId}/tasks`).then(res => setTasks(res.data));
    };

    useEffect(() => {
        fetchTasks();
    }, []);

    const handleDone = async (id) => {
        try {
            await api.post(`/tasks/${id}/done`);
            setTasks(tasks.filter(t => t.id !== id));
        } catch (error) {
            alert("Error marking task done");
        }
    };

    return (
        <div className="space-y-6">
            <div>
                <h2 className="text-3xl font-bold">Commitments</h2>
                <p className="text-slate-400 mt-2">Tasks extracted from your conversations.</p>
            </div>

            <div className="grid gap-4">
                {tasks.length === 0 && (
                    <div className="text-center py-12 text-slate-500">No open tasks. Great job!</div>
                )}

                {tasks.map(task => (
                    <Card key={task.id} className="flex items-center justify-between gap-4">
                        <div className="flex items-start gap-4">
                            <div className="mt-1">
                                <div className="w-6 h-6 rounded-full border-2 border-slate-500 flex items-center justify-center">
                                    <div className="w-3 h-3 rounded-full bg-transparent" />
                                </div>
                            </div>
                            <div>
                                <h4 className="text-lg font-medium">{task.text}</h4>
                                <div className="flex items-center gap-4 mt-2">
                                    {task.due_date && (
                                        <div className="flex items-center gap-1 text-sm text-yellow-400">
                                            <Calendar size={14} />
                                            <span>Due: {new Date(task.due_date).toLocaleDateString()}</span>
                                        </div>
                                    )}
                                    <span className="text-sm text-slate-500">Created: {new Date(task.created_at).toLocaleDateString()}</span>
                                </div>
                            </div>
                        </div>

                        <Button variant="secondary" onClick={() => handleDone(task.id)} className="shrink-0">
                            <Check size={18} /> Mark Done
                        </Button>
                    </Card>
                ))}
            </div>
        </div>
    );
}
