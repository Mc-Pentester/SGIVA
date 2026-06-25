import { useState, useEffect } from 'react';
import { useTranslation } from 'react-i18next';
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet';
import L from 'leaflet';
import 'leaflet/dist/leaflet.css';
import api from '@/lib/api';
import { Infrastructure } from '@/types';
import { Building2, MapPin, AlertTriangle, Plus, Edit, Trash2 } from 'lucide-react';

// Fix for default marker icon
delete (L.Icon.Default.prototype as any)._getIconUrl;
L.Icon.Default.mergeOptions({
  iconRetinaUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.7.1/images/marker-icon-2x.png',
  iconUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.7.1/images/marker-icon.png',
  shadowUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.7.1/images/marker-shadow.png',
});

export default function InfrastructureMapPage() {
  const { t } = useTranslation();
  const [infrastructures, setInfrastructures] = useState<Infrastructure[]>([]);
  const [loading, setLoading] = useState(true);
  const [selectedType, setSelectedType] = useState<string>('all');
  const [showForm, setShowForm] = useState(false);
  const [editingInfra, setEditingInfra] = useState<Infrastructure | null>(null);
  const [formData, setFormData] = useState({
    name: '',
    infrastructure_type: '',
    description: '',
    latitude: 0,
    longitude: 0,
    address: '',
    status: 'operational',
    priority: 'medium',
  });

  useEffect(() => {
    fetchInfrastructures();
  }, []);

  const fetchInfrastructures = async () => {
    try {
      const response = await api.get('/infrastructure/infrastructures/');
      setInfrastructures(response.data.results || response.data);
    } catch (error) {
      console.error('Error fetching infrastructures:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleCreate = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await api.post('/infrastructure/infrastructures/', formData);
      setShowForm(false);
      setFormData({
        name: '', infrastructure_type: '', description: '', latitude: 0,
        longitude: 0, address: '', status: 'operational', priority: 'medium',
      });
      fetchInfrastructures();
    } catch (error) {
      console.error('Error creating infrastructure:', error);
      alert('Erreur lors de la création');
    }
  };

  const handleUpdate = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!editingInfra) return;
    try {
      await api.put(`/infrastructure/infrastructures/${editingInfra.id}/`, formData);
      setShowForm(false);
      setEditingInfra(null);
      setFormData({
        name: '', infrastructure_type: '', description: '', latitude: 0,
        longitude: 0, address: '', status: 'operational', priority: 'medium',
      });
      fetchInfrastructures();
    } catch (error) {
      console.error('Error updating infrastructure:', error);
      alert('Erreur lors de la modification');
    }
  };

  const handleDelete = async (id: number) => {
    if (!confirm('Êtes-vous sûr de vouloir supprimer cette infrastructure ?')) return;
    try {
      await api.delete(`/infrastructure/infrastructures/${id}/`);
      fetchInfrastructures();
    } catch (error) {
      console.error('Error deleting infrastructure:', error);
      alert('Erreur lors de la suppression');
    }
  };

  const openEditForm = (infra: Infrastructure) => {
    setEditingInfra(infra);
    setFormData({
      name: infra.name,
      infrastructure_type: infra.infrastructure_type.toString(),
      description: infra.description,
      latitude: infra.latitude || 0,
      longitude: infra.longitude || 0,
      address: infra.address || '',
      status: infra.status,
      priority: infra.priority || 'medium',
    });
    setShowForm(true);
  };

  const filteredInfrastructures = selectedType === 'all' 
    ? infrastructures 
    : infrastructures.filter(i => i.status === selectedType);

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
        <h1 className="text-2xl font-bold text-gray-900">{t('nav.infrastructure')}</h1>
        <div className="flex gap-2">
          <button
            onClick={() => { setShowForm(true); setEditingInfra(null); }}
            className="btn btn-primary flex items-center gap-2"
          >
            <Plus className="h-4 w-4" />
            Nouvelle infrastructure
          </button>
          <select 
            className="input w-auto"
            value={selectedType}
            onChange={(e) => setSelectedType(e.target.value)}
          >
            <option value="all">Tous les statuts</option>
            <option value="operational">Opérationnel</option>
            <option value="maintenance">En maintenance</option>
            <option value="damaged">Endommagé</option>
          </select>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Map */}
        <div className="lg:col-span-2 card p-0 overflow-hidden">
          <MapContainer
            center={[19.15, -72.3]} // Center of Artibonite region
            zoom={10}
            style={{ height: '600px', width: '100%' }}
          >
            <TileLayer
              url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
              attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
            />
            {filteredInfrastructures.map((infra) => {
              if (infra.latitude && infra.longitude) {
                return (
                  <Marker key={infra.id} position={[infra.latitude, infra.longitude]}>
                    <Popup>
                      <div className="p-2">
                        <h3 className="font-semibold">{infra.name}</h3>
                        <p className="text-sm text-gray-600">{infra.type_name}</p>
                        <p className="text-sm mt-1">
                          <span className={`px-2 py-1 rounded-full text-xs ${
                            infra.status === 'operational' ? 'bg-green-100 text-green-700' :
                            infra.status === 'maintenance' ? 'bg-yellow-100 text-yellow-700' :
                            'bg-red-100 text-red-700'
                          }`}>
                            {infra.status}
                          </span>
                        </p>
                      </div>
                    </Popup>
                  </Marker>
                );
              }
              return null;
            })}
          </MapContainer>
        </div>

        {/* Sidebar */}
        <div className="space-y-4">
          {/* Stats */}
          <div className="card">
            <h3 className="font-semibold text-gray-900 mb-4">Statistiques</h3>
            <div className="space-y-3">
              <div className="flex justify-between items-center">
                <span className="text-sm text-gray-600">Total</span>
                <span className="font-semibold">{infrastructures.length}</span>
              </div>
              <div className="flex justify-between items-center">
                <span className="text-sm text-gray-600">Opérationnel</span>
                <span className="font-semibold text-green-600">
                  {infrastructures.filter(i => i.status === 'operational').length}
                </span>
              </div>
              <div className="flex justify-between items-center">
                <span className="text-sm text-gray-600">En maintenance</span>
                <span className="font-semibold text-yellow-600">
                  {infrastructures.filter(i => i.status === 'maintenance').length}
                </span>
              </div>
              <div className="flex justify-between items-center">
                <span className="text-sm text-gray-600">Endommagé</span>
                <span className="font-semibold text-red-600">
                  {infrastructures.filter(i => i.status === 'damaged').length}
                </span>
              </div>
            </div>
          </div>

          {/* List */}
          <div className="card">
            <h3 className="font-semibold text-gray-900 mb-4">Infrastructures</h3>
            <div className="space-y-3 max-h-96 overflow-y-auto">
              {filteredInfrastructures.map((infra) => (
                <div key={infra.id} className="p-3 bg-gray-50 rounded-lg hover:bg-gray-100">
                  <div className="flex items-start gap-3">
                    <div className={`p-2 rounded-lg ${
                      infra.status === 'operational' ? 'bg-green-100' :
                      infra.status === 'maintenance' ? 'bg-yellow-100' :
                      'bg-red-100'
                    }`}>
                      {infra.status === 'damaged' ? (
                        <AlertTriangle className="h-4 w-4 text-red-600" />
                      ) : (
                        <Building2 className="h-4 w-4 text-gray-600" />
                      )}
                    </div>
                    <div className="flex-1">
                      <h4 className="font-medium text-gray-900 text-sm">{infra.name}</h4>
                      <p className="text-xs text-gray-600 mt-1">{infra.type_name}</p>
                      {infra.address && (
                        <div className="flex items-center gap-1 mt-1">
                          <MapPin className="h-3 w-3 text-gray-400" />
                          <span className="text-xs text-gray-500">{infra.address}</span>
                        </div>
                      )}
                    </div>
                    <div className="flex gap-1">
                      <button
                        onClick={() => openEditForm(infra)}
                        className="p-1 hover:bg-gray-200 rounded"
                        title="Modifier"
                      >
                        <Edit className="h-3 w-3 text-gray-600" />
                      </button>
                      <button
                        onClick={() => handleDelete(infra.id)}
                        className="p-1 hover:bg-red-100 rounded"
                        title="Supprimer"
                      >
                        <Trash2 className="h-3 w-3 text-red-600" />
                      </button>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>

      {/* Form Modal */}
      {showForm && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <div className="bg-white rounded-lg p-6 w-full max-w-2xl max-h-[90vh] overflow-y-auto">
            <h2 className="text-xl font-bold mb-4">
              {editingInfra ? 'Modifier infrastructure' : 'Nouvelle infrastructure'}
            </h2>
            <form onSubmit={editingInfra ? handleUpdate : handleCreate} className="space-y-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Nom</label>
                <input
                  type="text"
                  className="input"
                  value={formData.name}
                  onChange={(e) => setFormData({...formData, name: e.target.value})}
                  required
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Description</label>
                <textarea
                  className="input"
                  rows={3}
                  value={formData.description}
                  onChange={(e) => setFormData({...formData, description: e.target.value})}
                />
              </div>
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Latitude</label>
                  <input
                    type="number"
                    className="input"
                    value={formData.latitude}
                    onChange={(e) => setFormData({...formData, latitude: parseFloat(e.target.value) || 0})}
                    step="any"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Longitude</label>
                  <input
                    type="number"
                    className="input"
                    value={formData.longitude}
                    onChange={(e) => setFormData({...formData, longitude: parseFloat(e.target.value) || 0})}
                    step="any"
                  />
                </div>
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Adresse</label>
                <input
                  type="text"
                  className="input"
                  value={formData.address}
                  onChange={(e) => setFormData({...formData, address: e.target.value})}
                />
              </div>
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Statut</label>
                  <select
                    className="input"
                    value={formData.status}
                    onChange={(e) => setFormData({...formData, status: e.target.value})}
                  >
                    <option value="operational">Opérationnel</option>
                    <option value="maintenance">En maintenance</option>
                    <option value="damaged">Endommagé</option>
                    <option value="abandoned">Abandonné</option>
                    <option value="construction">En construction</option>
                  </select>
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Priorité</label>
                  <select
                    className="input"
                    value={formData.priority}
                    onChange={(e) => setFormData({...formData, priority: e.target.value})}
                  >
                    <option value="low">Faible</option>
                    <option value="medium">Moyenne</option>
                    <option value="high">Haute</option>
                    <option value="critical">Critique</option>
                  </select>
                </div>
              </div>
              <div className="flex justify-end gap-3 mt-6">
                <button
                  type="button"
                  onClick={() => { setShowForm(false); setEditingInfra(null); }}
                  className="btn btn-secondary"
                >
                  Annuler
                </button>
                <button type="submit" className="btn btn-primary">
                  {editingInfra ? 'Modifier' : 'Créer'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
