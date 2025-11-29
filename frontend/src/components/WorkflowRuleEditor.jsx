import React, { useState, useEffect } from 'react';
import { Card, Button } from './ui';
import { X, Save } from 'lucide-react';

export default function WorkflowRuleEditor({ workflow, onSave, onCancel }) {
    const [formData, setFormData] = useState({
        name: '',
        trigger_type: 'good_bad',
        action_type: 'create_task',
        severity_threshold: 5,
        parameters: {},
        enabled: true
    });

    useEffect(() => {
        if (workflow) {
            setFormData(workflow);
        }
    }, [workflow]);

    const handleSubmit = (e) => {
        e.preventDefault();
        onSave(formData);
    };

    return (
        <div className="fixed inset-0 bg-black/80 flex items-center justify-center p-4 z-50">
            <Card className="w-full max-w-2xl max-h-[90vh] overflow-y-auto bg-surface border-white/20">
                <div className="flex justify-between items-center mb-6">
                    <h2 className="text-2xl font-bold">{workflow ? 'Edit Workflow' : 'New Workflow'}</h2>
                    <button onClick={onCancel} className="text-slate-400 hover:text-white">
                        <X size={24} />
                    </button>
                </div>

                <form onSubmit={handleSubmit} className="space-y-6">
                    <div>
                        <label className="block text-sm font-medium mb-2">Workflow Name</label>
                        <input
                            type="text"
                            required
                            className="w-full bg-background border border-white/10 rounded-lg p-3 focus:border-primary outline-none"
                            value={formData.name}
                            onChange={e => setFormData({ ...formData, name: e.target.value })}
                            placeholder="e.g., Auto-escalate bad feedback"
                        />
                    </div>

                    <div className="grid grid-cols-2 gap-6">
                        <div>
                            <label className="block text-sm font-medium mb-2">Trigger</label>
                            <select
                                className="w-full bg-background border border-white/10 rounded-lg p-3 focus:border-primary outline-none"
                                value={formData.trigger_type}
                                onChange={e => setFormData({ ...formData, trigger_type: e.target.value })}
                            >
                                <option value="good_bad">Sentiment (Good/Bad)</option>
                                <option value="mention">Mention</option>
                                <option value="task">Task Detected</option>
                            </select>
                        </div>

                        <div>
                            <label className="block text-sm font-medium mb-2">Action</label>
                            <select
                                className="w-full bg-background border border-white/10 rounded-lg p-3 focus:border-primary outline-none"
                                value={formData.action_type}
                                onChange={e => setFormData({ ...formData, action_type: e.target.value })}
                            >
                                <option value="create_task">Create Task</option>
                                <option value="send_dm">Send DM</option>
                                <option value="auto_draft">Draft Reply</option>
                                <option value="escalate">Escalate Alert</option>
                            </select>
                        </div>
                    </div>

                    {formData.trigger_type === 'good_bad' && (
                        <div className="bg-white/5 p-4 rounded-lg space-y-4">
                            <h4 className="font-medium text-sm text-slate-400">Sentiment Settings</h4>
                            <div>
                                <label className="block text-sm font-medium mb-2">Trigger On</label>
                                <div className="flex gap-4">
                                    <label className="flex items-center gap-2 cursor-pointer">
                                        <input
                                            type="radio"
                                            name="trigger_on"
                                            checked={formData.parameters.trigger_on === 'BAD'}
                                            onChange={() => setFormData({
                                                ...formData,
                                                parameters: { ...formData.parameters, trigger_on: 'BAD' }
                                            })}
                                        />
                                        <span className="text-red-400">Bad Sentiment</span>
                                    </label>
                                    <label className="flex items-center gap-2 cursor-pointer">
                                        <input
                                            type="radio"
                                            name="trigger_on"
                                            checked={formData.parameters.trigger_on === 'GOOD'}
                                            onChange={() => setFormData({
                                                ...formData,
                                                parameters: { ...formData.parameters, trigger_on: 'GOOD' }
                                            })}
                                        />
                                        <span className="text-green-400">Good Sentiment</span>
                                    </label>
                                </div>
                            </div>

                            <div>
                                <label className="block text-sm font-medium mb-2">
                                    Severity Threshold (0-10): {formData.severity_threshold}
                                </label>
                                <input
                                    type="range"
                                    min="0"
                                    max="10"
                                    className="w-full accent-primary"
                                    value={formData.severity_threshold || 0}
                                    onChange={e => setFormData({ ...formData, severity_threshold: parseInt(e.target.value) })}
                                />
                            </div>
                        </div>
                    )}

                    {formData.trigger_type === 'mention' && (
                        <div className="bg-white/5 p-4 rounded-lg">
                            <label className="block text-sm font-medium mb-2">Mention Type</label>
                            <select
                                className="w-full bg-background border border-white/10 rounded-lg p-3"
                                value={formData.parameters.mention_type || 'bot'}
                                onChange={e => setFormData({
                                    ...formData,
                                    parameters: { ...formData.parameters, mention_type: e.target.value }
                                })}
                            >
                                <option value="bot">Bot Mention (@bot)</option>
                                <option value="assignment">Task Assignment ("assign to...")</option>
                            </select>
                        </div>
                    )}

                    <div className="flex justify-end gap-3 pt-4 border-t border-white/10">
                        <Button type="button" variant="outline" onClick={onCancel}>Cancel</Button>
                        <Button type="submit" className="flex items-center gap-2">
                            <Save size={18} /> Save Workflow
                        </Button>
                    </div>
                </form>
            </Card>
        </div>
    );
}
