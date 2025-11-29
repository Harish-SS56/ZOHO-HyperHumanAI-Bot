import React, { useEffect, useState } from 'react';
import { Card, Button, Badge } from '../components/ui';
import api from '../api/client';
import { Send, Trash2, Edit3 } from 'lucide-react';

export default function Drafts() {
    const userId = "1001";
    const [drafts, setDrafts] = useState([]);

    const fetchDrafts = () => {
        api.get(`/${userId}/drafts`).then(res => setDrafts(res.data));
    };

    useEffect(() => {
        fetchDrafts();
    }, []);

    const handleApprove = async (id) => {
        try {
            await api.post(`/drafts/${id}/approve`);
            setDrafts(drafts.filter(d => d.id !== id));
        } catch (error) {
            alert("Error approving draft");
        }
    };

    return (
        <div className="space-y-6">
            <div>
                <h2 className="text-3xl font-bold">Pending Drafts</h2>
                <p className="text-slate-400 mt-2">Review and approve AI-generated replies.</p>
            </div>

            <div className="grid gap-4">
                {drafts.length === 0 && (
                    <div className="text-center py-12 text-slate-500">No pending drafts. You're all caught up!</div>
                )}

                {drafts.map(draft => (
                    <Card key={draft.id} className="group hover:border-primary/50 transition-colors">
                        <div className="flex justify-between items-start gap-4">
                            <div className="flex-1">
                                <div className="flex items-center gap-2 mb-2">
                                    <Badge variant="warning">Pending Review</Badge>
                                    <span className="text-sm text-slate-500">Chat ID: {draft.chat_id}</span>
                                </div>

                                <div className="bg-white/5 p-3 rounded-lg mb-3">
                                    <p className="text-sm text-slate-400 mb-1">Incoming Message:</p>
                                    <p className="italic text-slate-300">"{draft.origin_message?.text}"</p>
                                </div>

                                <div className="bg-blue-500/10 border border-blue-500/20 p-4 rounded-lg">
                                    <p className="text-sm text-blue-300 mb-1 font-medium">Proposed Reply:</p>
                                    <p className="text-white">{draft.reply_text}</p>
                                </div>
                            </div>

                            <div className="flex flex-col gap-2">
                                <Button onClick={() => handleApprove(draft.id)} className="flex items-center gap-2">
                                    <Send size={16} /> Approve
                                </Button>
                                <Button variant="outline" className="flex items-center gap-2">
                                    <Edit3 size={16} /> Edit
                                </Button>
                                <Button variant="danger" className="flex items-center gap-2">
                                    <Trash2 size={16} /> Discard
                                </Button>
                            </div>
                        </div>
                    </Card>
                ))}
            </div>
        </div>
    );
}
