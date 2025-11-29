import React, { useState, useEffect } from 'react';
import { Button } from '../components/ui';
import WorkflowCard from '../components/WorkflowCard';
import WorkflowRuleEditor from '../components/WorkflowRuleEditor';
import api from '../api/client';
import { Plus, Loader2 } from 'lucide-react';

export default function Workflows() {
    const userId = "1001";
    const [workflows, setWorkflows] = useState([]);
    const [loading, setLoading] = useState(true);
    const [isEditorOpen, setIsEditorOpen] = useState(false);
    const [editingWorkflow, setEditingWorkflow] = useState(null);

    const fetchWorkflows = async () => {
        try {
            const res = await api.get(`/${userId}/workflows`);
            setWorkflows(res.data);
        } catch (err) {
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchWorkflows();
    }, []);

    const handleSave = async (data) => {
        try {
            if (editingWorkflow) {
                await api.put(`/workflows/${editingWorkflow.id}`, data);
            } else {
                await api.post(`/${userId}/workflows`, data);
            }
            setIsEditorOpen(false);
            setEditingWorkflow(null);
            fetchWorkflows();
        } catch (err) {
            alert("Failed to save workflow");
        }
    };

    const handleDelete = async (id) => {
        if (!confirm("Are you sure?")) return;
        try {
            await api.delete(`/workflows/${id}`);
            setWorkflows(workflows.filter(w => w.id !== id));
        } catch (err) {
            alert("Failed to delete");
        }
    };

    const handleToggle = async (workflow) => {
        try {
            await api.put(`/workflows/${workflow.id}`, { enabled: !workflow.enabled });
            fetchWorkflows();
        } catch (err) {
            console.error(err);
        }
    };

    if (loading) return <div className="flex justify-center p-12"><Loader2 className="animate-spin" /></div>;

    return (
        <div className="space-y-6">
            <div className="flex justify-between items-center">
                <div>
                    <h2 className="text-3xl font-bold">Automation Workflows</h2>
                    <p className="text-slate-400 mt-2">Define rules to automate your digital clone.</p>
                </div>
                <Button onClick={() => { setEditingWorkflow(null); setIsEditorOpen(true); }} className="flex items-center gap-2">
                    <Plus size={18} /> New Workflow
                </Button>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {workflows.map(wf => (
                    <WorkflowCard
                        key={wf.id}
                        workflow={wf}
                        onEdit={(w) => { setEditingWorkflow(w); setIsEditorOpen(true); }}
                        onDelete={handleDelete}
                        onToggle={handleToggle}
                    />
                ))}
            </div>

            {workflows.length === 0 && (
                <div className="text-center py-12 border-2 border-dashed border-white/10 rounded-xl">
                    <p className="text-slate-500">No workflows defined yet.</p>
                    <Button variant="outline" className="mt-4" onClick={() => setIsEditorOpen(true)}>
                        Create your first rule
                    </Button>
                </div>
            )}

            {isEditorOpen && (
                <WorkflowRuleEditor
                    workflow={editingWorkflow}
                    onSave={handleSave}
                    onCancel={() => setIsEditorOpen(false)}
                />
            )}
        </div>
    );
}
