import React from 'react';
import { Card, Button, Badge } from './ui';
import { Edit, Trash2, Power, PowerOff } from 'lucide-react';

export default function WorkflowCard({ workflow, onEdit, onDelete, onToggle }) {
    return (
        <Card className="group hover:border-primary/50 transition-all">
            <div className="flex justify-between items-start">
                <div>
                    <div className="flex items-center gap-3 mb-2">
                        <h3 className="font-bold text-lg">{workflow.name}</h3>
                        {workflow.enabled ? (
                            <Badge variant="success">Active</Badge>
                        ) : (
                            <Badge variant="default">Disabled</Badge>
                        )}
                    </div>

                    <div className="space-y-1 text-sm text-slate-400">
                        <div className="flex items-center gap-2">
                            <span className="w-16 font-medium text-slate-500">Trigger:</span>
                            <span className="text-blue-400 font-mono">{workflow.trigger_type}</span>
                        </div>
                        <div className="flex items-center gap-2">
                            <span className="w-16 font-medium text-slate-500">Action:</span>
                            <span className="text-purple-400 font-mono">{workflow.action_type}</span>
                        </div>
                        {workflow.severity_threshold && (
                            <div className="flex items-center gap-2">
                                <span className="w-16 font-medium text-slate-500">Severity:</span>
                                <span>&ge; {workflow.severity_threshold}</span>
                            </div>
                        )}
                    </div>
                </div>

                <div className="flex gap-2 opacity-0 group-hover:opacity-100 transition-opacity">
                    <Button variant="secondary" onClick={() => onToggle(workflow)} className="p-2">
                        {workflow.enabled ? <Power size={16} /> : <PowerOff size={16} />}
                    </Button>
                    <Button variant="outline" onClick={() => onEdit(workflow)} className="p-2">
                        <Edit size={16} />
                    </Button>
                    <Button variant="danger" onClick={() => onDelete(workflow.id)} className="p-2">
                        <Trash2 size={16} />
                    </Button>
                </div>
            </div>
        </Card>
    );
}
