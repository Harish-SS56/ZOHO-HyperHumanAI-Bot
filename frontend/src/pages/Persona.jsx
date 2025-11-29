import React, { useEffect, useState } from 'react';
import { Card, Button } from '../components/ui';
import api from '../api/client';
import { Save, Loader2 } from 'lucide-react';

export default function Persona() {
    const userId = "1001";
    const [loading, setLoading] = useState(true);
    const [saving, setSaving] = useState(false);
    const [data, setData] = useState({
        persona: {
            tone: "casual",
            allowed_actions: [],
            escalate_words: [],
            dnd: false
        },
        opt_in: false
    });

    useEffect(() => {
        api.get(`/${userId}/persona`)
            .then(res => setData(res.data))
            .catch(err => console.error(err))
            .finally(() => setLoading(false));
    }, []);

    const handleSave = async () => {
        setSaving(true);
        try {
            console.log('Saving persona data:', data);
            const response = await api.post(`/${userId}/persona`, data);
            console.log('Save response:', response);
            alert("Settings saved successfully! ✅");
        } catch (error) {
            console.error('Save error:', error);
            console.error('Error response:', error.response);
            const errorMsg = error.response?.data?.detail || error.message || 'Unknown error';
            alert(`Failed to save: ${errorMsg}`);
        } finally {
            setSaving(false);
        }
    };

    if (loading) return <div className="flex justify-center p-12"><Loader2 className="animate-spin" /></div>;

    return (
        <div className="space-y-6">
            <div className="flex justify-between items-center">
                <div>
                    <h2 className="text-3xl font-bold">Persona Settings</h2>
                    <p className="text-slate-400 mt-2">Configure how your digital clone behaves.</p>
                </div>
                <Button onClick={handleSave} disabled={saving} className="flex items-center gap-2">
                    {saving ? <Loader2 className="animate-spin" size={18} /> : <Save size={18} />}
                    Save Changes
                </Button>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <Card>
                    <h3 className="text-lg font-bold mb-6">General Configuration</h3>

                    <div className="space-y-6">
                        <div className="flex items-center justify-between p-4 bg-white/5 rounded-lg">
                            <div>
                                <h4 className="font-medium">Activate Clone</h4>
                                <p className="text-sm text-slate-400">Enable AI processing for incoming messages</p>
                            </div>
                            <label className="relative inline-flex items-center cursor-pointer">
                                <input
                                    type="checkbox"
                                    className="sr-only peer"
                                    checked={data.opt_in}
                                    onChange={e => setData({ ...data, opt_in: e.target.checked })}
                                />
                                <div className="w-11 h-6 bg-slate-700 peer-focus:outline-none rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-blue-600"></div>
                            </label>
                        </div>

                        <div className="flex items-center justify-between p-4 bg-white/5 rounded-lg">
                            <div>
                                <h4 className="font-medium">Do Not Disturb</h4>
                                <p className="text-sm text-slate-400">Only schedule replies, never auto-send</p>
                            </div>
                            <label className="relative inline-flex items-center cursor-pointer">
                                <input
                                    type="checkbox"
                                    className="sr-only peer"
                                    checked={data.persona.dnd}
                                    onChange={e => setData({
                                        ...data,
                                        persona: { ...data.persona, dnd: e.target.checked }
                                    })}
                                />
                                <div className="w-11 h-6 bg-slate-700 peer-focus:outline-none rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-purple-600"></div>
                            </label>
                        </div>
                    </div>
                </Card>

                <Card>
                    <h3 className="text-lg font-bold mb-6">Behavior & Tone</h3>

                    <div className="space-y-4">
                        <div>
                            <label className="block text-sm font-medium mb-2">Response Tone</label>
                            <select
                                className="w-full bg-background border border-white/10 rounded-lg p-3 focus:outline-none focus:border-primary"
                                value={data.persona.tone}
                                onChange={e => setData({
                                    ...data,
                                    persona: { ...data.persona, tone: e.target.value }
                                })}
                            >
                                <option value="casual">Casual & Friendly</option>
                                <option value="professional">Professional & Concise</option>
                                <option value="enthusiastic">Enthusiastic</option>
                            </select>
                        </div>

                        <div>
                            <label className="block text-sm font-medium mb-2">Escalation Keywords (comma separated)</label>
                            <input
                                type="text"
                                className="w-full bg-background border border-white/10 rounded-lg p-3 focus:outline-none focus:border-primary"
                                value={data.persona.escalate_words.join(", ")}
                                onChange={e => setData({
                                    ...data,
                                    persona: { ...data.persona, escalate_words: e.target.value.split(",").map(s => s.trim()) }
                                })}
                            />
                            <p className="text-xs text-slate-500 mt-1">Messages containing these words will notify you immediately.</p>
                        </div>
                    </div>
                </Card>
            </div>
        </div>
    );
}
