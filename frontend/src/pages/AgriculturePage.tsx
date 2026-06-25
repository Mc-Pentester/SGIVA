import { useState, useEffect } from 'react';
import { useTranslation } from 'react-i18next';
import api from '@/lib/api';
import { Sprout, Calendar, TrendingUp, MapPin, Plus, Edit, Trash2 } from 'lucide-react';

interface Campaign {
  id: number;
  name: string;
  description: string;
  start_date: string;
  end_date: string;
  status: string;
  area_hectares: number;
}

interface Activity {
  id: number;
  description: string;
  activity_type: string;
  status: string;
  scheduled_date: string;
  zone_name?: string;
}

export default function AgriculturePage() {
  const { t } = useTranslation();
  const [campaigns, setCampaigns] = useState<Campaign[]>([]);
  const [activities, setActivities] = useState<Activity[]>([]);
  const [loading, setLoading] = useState(true);
  const [showCampaignForm, setShowCampaignForm] = useState(false);
  const [editingCampaign, setEditingCampaign] = useState<Campaign | null>(null);
  const [campaignForm, setCampaignForm] = useState({
    name: '',
    description: '',
    start_date: '',
    end_date: '',
    status: 'planned',
    area_hectares: 0,
  });

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      const [campaignsRes, activitiesRes] = await Promise.all([
        api.get('/agriculture/campaigns/'),
        api.get('/agriculture/activities/'),
      ]);
      setCampaigns(campaignsRes.data.results || campaignsRes.data);
      setActivities(activitiesRes.data.results || activitiesRes.data);
    } catch (error) {
      console.error('Error fetching data:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleCreateCampaign = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await api.post('/agriculture/campaigns/', campaignForm);
      setShowCampaignForm(false);
      setCampaignForm({
        name: '', description: '', start_date: '', end_date: '', status: 'planned', area_hectares: 0,
      });
      fetchData();
    } catch (error) {
      console.error('Error creating campaign:', error);
      alert('Erreur lors de la création');
    }
  };

  const handleUpdateCampaign = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!editingCampaign) return;
    try {
      await api.put(`/agriculture/campaigns/${editingCampaign.id}/`, campaignForm);
      setShowCampaignForm(false);
      setEditingCampaign(null);
      setCampaignForm({
        name: '', description: '', start_date: '', end_date: '', status: 'planned', area_hectares: 0,
      });
      fetchData();
    } catch (error) {
      console.error('Error updating campaign:', error);
      alert('Erreur lors de la modification');
    }
  };

  const handleDeleteCampaign = async (id: number) => {
    if (!confirm('Êtes-vous sûr de vouloir supprimer cette campagne ?')) return;
    try {
      await api.delete(`/agriculture/campaigns/${id}/`);
      fetchData();
    } catch (error) {
      console.error('Error deleting campaign:', error);
      alert('Erreur lors de la suppression');
    }
  };

  const openEditCampaign = (campaign: Campaign) => {
    setEditingCampaign(campaign);
    setCampaignForm({
      name: campaign.name,
      description: campaign.description,
      start_date: campaign.start_date.split('T')[0],
      end_date: campaign.end_date.split('T')[0],
      status: campaign.status,
      area_hectares: campaign.area_hectares,
    });
    setShowCampaignForm(true);
  };

  const stats = [
    { name: 'Campagnes actives', value: campaigns.filter(c => c.status === 'active').length, icon: Sprout },
    { name: 'Activités en cours', value: activities.filter(a => a.status === 'in_progress').length, icon: TrendingUp },
    { name: 'Total activités', value: activities.length, icon: Calendar },
  ];

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-2xl font-bold text-gray-900">{t('nav.agriculture')}</h1>
        <button
          onClick={() => { setShowCampaignForm(true); setEditingCampaign(null); }}
          className="btn btn-primary flex items-center gap-2"
        >
          <Plus className="h-4 w-4" />
          Nouvelle campagne
        </button>
      </div>

      {/* Stats */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {stats.map((stat) => {
          const Icon = stat.icon;
          return (
            <div key={stat.name} className="card">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-gray-600">{stat.name}</p>
                  <p className="text-2xl font-bold text-gray-900 mt-1">{stat.value}</p>
                </div>
                <div className="p-3 bg-primary-100 rounded-lg">
                  <Icon className="h-6 w-6 text-primary-600" />
                </div>
              </div>
            </div>
          );
        })}
      </div>

      {/* Campaigns */}
      <div className="card">
        <h2 className="text-lg font-semibold text-gray-900 mb-4">Campagnes</h2>
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead>
              <tr className="border-b border-gray-200">
                <th className="text-left py-3 px-4 font-medium text-gray-700">Nom</th>
                <th className="text-left py-3 px-4 font-medium text-gray-700">Période</th>
                <th className="text-left py-3 px-4 font-medium text-gray-700">Surface (ha)</th>
                <th className="text-left py-3 px-4 font-medium text-gray-700">Statut</th>
                <th className="text-left py-3 px-4 font-medium text-gray-700">Actions</th>
              </tr>
            </thead>
            <tbody>
              {campaigns.map((campaign) => (
                <tr key={campaign.id} className="border-b border-gray-100 hover:bg-gray-50">
                  <td className="py-3 px-4">
                    <div className="font-medium text-gray-900">{campaign.name}</div>
                    <div className="text-sm text-gray-600">{campaign.description}</div>
                  </td>
                  <td className="py-3 px-4 text-gray-600">
                    {new Date(campaign.start_date).toLocaleDateString()} - {new Date(campaign.end_date).toLocaleDateString()}
                  </td>
                  <td className="py-3 px-4 text-gray-600">{campaign.area_hectares}</td>
                  <td className="py-3 px-4">
                    <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                      campaign.status === 'active' ? 'bg-green-100 text-green-700' :
                      campaign.status === 'completed' ? 'bg-blue-100 text-blue-700' :
                      campaign.status === 'planned' ? 'bg-yellow-100 text-yellow-700' :
                      'bg-gray-100 text-gray-700'
                    }`}>
                      {campaign.status}
                    </span>
                  </td>
                  <td className="py-3 px-4">
                    <div className="flex gap-2">
                      <button
                        onClick={() => openEditCampaign(campaign)}
                        className="p-2 hover:bg-gray-100 rounded"
                        title="Modifier"
                      >
                        <Edit className="h-4 w-4 text-gray-600" />
                      </button>
                      <button
                        onClick={() => handleDeleteCampaign(campaign.id)}
                        className="p-2 hover:bg-red-100 rounded"
                        title="Supprimer"
                      >
                        <Trash2 className="h-4 w-4 text-red-600" />
                      </button>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Activities */}
      <div className="card">
        <h2 className="text-lg font-semibold text-gray-900 mb-4">Activités récentes</h2>
        <div className="space-y-3">
          {activities.slice(0, 10).map((activity) => (
            <div key={activity.id} className="p-4 bg-gray-50 rounded-lg hover:bg-gray-100">
              <div className="flex items-start gap-3">
                <div className="p-2 bg-primary-100 rounded-lg">
                  <Sprout className="h-5 w-5 text-primary-600" />
                </div>
                <div className="flex-1">
                  <h4 className="font-medium text-gray-900">{activity.activity_type}</h4>
                  <p className="text-sm text-gray-600 mt-1">{activity.description}</p>
                  <div className="flex items-center gap-4 mt-2 text-xs text-gray-500">
                    <span className="flex items-center gap-1">
                      <Calendar className="h-3 w-3" />
                      {new Date(activity.scheduled_date).toLocaleDateString()}
                    </span>
                    {activity.zone_name && (
                      <span className="flex items-center gap-1">
                        <MapPin className="h-3 w-3" />
                        {activity.zone_name}
                      </span>
                    )}
                  </div>
                </div>
                <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                  activity.status === 'completed' ? 'bg-green-100 text-green-700' :
                  activity.status === 'in_progress' ? 'bg-blue-100 text-blue-700' :
                  activity.status === 'pending' ? 'bg-yellow-100 text-yellow-700' :
                  'bg-gray-100 text-gray-700'
                }`}>
                  {activity.status}
                </span>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Campaign Form Modal */}
      {showCampaignForm && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <div className="bg-white rounded-lg p-6 w-full max-w-2xl max-h-[90vh] overflow-y-auto">
            <h2 className="text-xl font-bold mb-4">
              {editingCampaign ? 'Modifier campagne' : 'Nouvelle campagne'}
            </h2>
            <form onSubmit={editingCampaign ? handleUpdateCampaign : handleCreateCampaign} className="space-y-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Nom</label>
                <input
                  type="text"
                  className="input"
                  value={campaignForm.name}
                  onChange={(e) => setCampaignForm({...campaignForm, name: e.target.value})}
                  required
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Description</label>
                <textarea
                  className="input"
                  rows={3}
                  value={campaignForm.description}
                  onChange={(e) => setCampaignForm({...campaignForm, description: e.target.value})}
                />
              </div>
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Date de début</label>
                  <input
                    type="date"
                    className="input"
                    value={campaignForm.start_date}
                    onChange={(e) => setCampaignForm({...campaignForm, start_date: e.target.value})}
                    required
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Date de fin</label>
                  <input
                    type="date"
                    className="input"
                    value={campaignForm.end_date}
                    onChange={(e) => setCampaignForm({...campaignForm, end_date: e.target.value})}
                    required
                  />
                </div>
              </div>
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Statut</label>
                  <select
                    className="input"
                    value={campaignForm.status}
                    onChange={(e) => setCampaignForm({...campaignForm, status: e.target.value})}
                  >
                    <option value="planned">Planifiée</option>
                    <option value="active">Active</option>
                    <option value="completed">Terminée</option>
                    <option value="cancelled">Annulée</option>
                  </select>
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Surface (hectares)</label>
                  <input
                    type="number"
                    className="input"
                    value={campaignForm.area_hectares}
                    onChange={(e) => setCampaignForm({...campaignForm, area_hectares: parseFloat(e.target.value) || 0})}
                    min="0"
                    step="0.1"
                  />
                </div>
              </div>
              <div className="flex justify-end gap-3 mt-6">
                <button
                  type="button"
                  onClick={() => { setShowCampaignForm(false); setEditingCampaign(null); }}
                  className="btn btn-secondary"
                >
                  Annuler
                </button>
                <button type="submit" className="btn btn-primary">
                  {editingCampaign ? 'Modifier' : 'Créer'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
