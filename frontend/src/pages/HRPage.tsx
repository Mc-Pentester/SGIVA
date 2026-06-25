import { useState, useEffect } from 'react';
import { useTranslation } from 'react-i18next';
import api from '@/lib/api';
import { Users, Calendar, TrendingUp, Building2, Plus, Edit, Trash2 } from 'lucide-react';

interface Employee {
  id: number;
  username: string;
  first_name: string;
  last_name: string;
  email: string;
  fonction: string;
  direction_name?: string;
  service_name?: string;
  section_name?: string;
  phone: string;
  nif?: string;
  ninu?: string;
  is_active: boolean;
  direction?: number;
  service?: number;
  section?: number;
}

interface Direction {
  id: number;
  name: string;
}

interface Service {
  id: number;
  name: string;
}

interface Section {
  id: number;
  name: string;
}

export default function HRPage() {
  const { t } = useTranslation();
  const [employees, setEmployees] = useState<Employee[]>([]);
  const [directions, setDirections] = useState<Direction[]>([]);
  const [services, setServices] = useState<Service[]>([]);
  const [sections, setSections] = useState<Section[]>([]);
  const [loading, setLoading] = useState(true);
  const [showForm, setShowForm] = useState(false);
  const [editingEmployee, setEditingEmployee] = useState<Employee | null>(null);
  const [formData, setFormData] = useState({
    username: '',
    email: '',
    first_name: '',
    last_name: '',
    fonction: 'agent',
    phone: '',
    nif: '',
    ninu: '',
    direction: '',
    service: '',
    section: '',
    password: '',
  });

  useEffect(() => {
    fetchEmployees();
    fetchDirections();
  }, []);

  const fetchEmployees = async () => {
    try {
      const response = await api.get('/users/users/');
      setEmployees(response.data.results || response.data);
    } catch (error) {
      console.error('Error fetching employees:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchDirections = async () => {
    try {
      const response = await api.get('/users/directions/');
      setDirections(response.data.results || response.data);
    } catch (error) {
      console.error('Error fetching directions:', error);
    }
  };

  const fetchServices = async (directionId: string) => {
    try {
      const response = await api.get('/users/services/', { params: { direction: directionId } });
      setServices(response.data.results || response.data);
    } catch (error) {
      console.error('Error fetching services:', error);
    }
  };

  const fetchSections = async (serviceId: string) => {
    try {
      const response = await api.get('/users/sections/', { params: { service: serviceId } });
      setSections(response.data.results || response.data);
    } catch (error) {
      console.error('Error fetching sections:', error);
    }
  };

  const handleCreate = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await api.post('/users/users/', formData);
      setShowForm(false);
      setFormData({
        username: '', email: '', first_name: '', last_name: '',
        fonction: 'agent', phone: '', nif: '', ninu: '', direction: '', service: '', section: '', password: '',
      });
      fetchEmployees();
    } catch (error) {
      console.error('Error creating employee:', error);
      alert('Erreur lors de la création');
    }
  };

  const handleUpdate = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!editingEmployee) return;
    try {
      await api.put(`/users/users/${editingEmployee.id}/`, formData);
      setShowForm(false);
      setEditingEmployee(null);
      setFormData({
        username: '', email: '', first_name: '', last_name: '',
        fonction: 'agent', phone: '', nif: '', ninu: '', direction: '', service: '', section: '', password: '',
      });
      fetchEmployees();
    } catch (error) {
      console.error('Error updating employee:', error);
      alert('Erreur lors de la modification');
    }
  };

  const handleDelete = async (id: number) => {
    if (!confirm('Êtes-vous sûr de vouloir supprimer cet employé ?')) return;
    try {
      await api.delete(`/users/users/${id}/`);
      fetchEmployees();
    } catch (error) {
      console.error('Error deleting employee:', error);
      alert('Erreur lors de la suppression');
    }
  };

  const openEditForm = (employee: Employee) => {
    setEditingEmployee(employee);
    setFormData({
      username: employee.username,
      email: employee.email,
      first_name: employee.first_name,
      last_name: employee.last_name,
      fonction: employee.fonction,
      phone: employee.phone,
      nif: employee.nif || '',
      ninu: employee.ninu || '',
      direction: employee.direction?.toString() || '',
      service: employee.service?.toString() || '',
      section: employee.section?.toString() || '',
      password: '',
    });
    setShowForm(true);
  };

  const stats = [
    { name: 'Total employés', value: employees.length, icon: Users },
    { name: 'Actifs', value: employees.filter(e => e.is_active).length, icon: TrendingUp },
    { name: 'Directions', value: [...new Set(employees.map(e => e.direction_name).filter(Boolean))].length, icon: Building2 },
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
        <h1 className="text-2xl font-bold text-gray-900">{t('nav.hr')}</h1>
        <button
          onClick={() => { setShowForm(true); setEditingEmployee(null); }}
          className="btn btn-primary flex items-center gap-2"
        >
          <Plus className="h-4 w-4" />
          Nouvel employé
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

      {/* Employees Table */}
      <div className="card">
        <h2 className="text-lg font-semibold text-gray-900 mb-4">Employés</h2>
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead>
              <tr className="border-b border-gray-200">
                <th className="text-left py-3 px-4 font-medium text-gray-700">Nom</th>
                <th className="text-left py-3 px-4 font-medium text-gray-700">Email</th>
                <th className="text-left py-3 px-4 font-medium text-gray-700">Fonction</th>
                <th className="text-left py-3 px-4 font-medium text-gray-700">NIF</th>
                <th className="text-left py-3 px-4 font-medium text-gray-700">NINU</th>
                <th className="text-left py-3 px-4 font-medium text-gray-700">Direction</th>
                <th className="text-left py-3 px-4 font-medium text-gray-700">Service</th>
                <th className="text-left py-3 px-4 font-medium text-gray-700">Section</th>
                <th className="text-left py-3 px-4 font-medium text-gray-700">Statut</th>
                <th className="text-left py-3 px-4 font-medium text-gray-700">Actions</th>
              </tr>
            </thead>
            <tbody>
              {employees.map((employee) => (
                <tr key={employee.id} className="border-b border-gray-100 hover:bg-gray-50">
                  <td className="py-3 px-4">
                    <div className="font-medium text-gray-900">
                      {employee.first_name} {employee.last_name}
                    </div>
                    <div className="text-sm text-gray-600">@{employee.username}</div>
                  </td>
                  <td className="py-3 px-4 text-gray-600">{employee.email}</td>
                  <td className="py-3 px-4">
                    <span className="capitalize">{employee.fonction}</span>
                  </td>
                  <td className="py-3 px-4 text-gray-600">{employee.nif || 'N/A'}</td>
                  <td className="py-3 px-4 text-gray-600">{employee.ninu || 'N/A'}</td>
                  <td className="py-3 px-4 text-gray-600">{employee.direction_name || 'N/A'}</td>
                  <td className="py-3 px-4 text-gray-600">{employee.service_name || 'N/A'}</td>
                  <td className="py-3 px-4 text-gray-600">{employee.section_name || 'N/A'}</td>
                  <td className="py-3 px-4">
                    <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                      employee.is_active ? 'bg-green-100 text-green-700' : 'bg-red-100 text-red-700'
                    }`}>
                      {employee.is_active ? 'Actif' : 'Inactif'}
                    </span>
                  </td>
                  <td className="py-3 px-4">
                    <div className="flex gap-2">
                      <button
                        onClick={() => openEditForm(employee)}
                        className="p-2 hover:bg-gray-100 rounded"
                        title="Modifier"
                      >
                        <Edit className="h-4 w-4 text-gray-600" />
                      </button>
                      <button
                        onClick={() => handleDelete(employee.id)}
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

      {/* Form Modal */}
      {showForm && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <div className="bg-white rounded-lg p-6 w-full max-w-2xl max-h-[90vh] overflow-y-auto">
            <h2 className="text-xl font-bold mb-4">
              {editingEmployee ? 'Modifier employé' : 'Nouvel employé'}
            </h2>
            <form onSubmit={editingEmployee ? handleUpdate : handleCreate} className="space-y-4">
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Nom d'utilisateur</label>
                  <input
                    type="text"
                    className="input"
                    value={formData.username}
                    onChange={(e) => setFormData({...formData, username: e.target.value})}
                    required
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Email</label>
                  <input
                    type="email"
                    className="input"
                    value={formData.email}
                    onChange={(e) => setFormData({...formData, email: e.target.value})}
                    required
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Prénom</label>
                  <input
                    type="text"
                    className="input"
                    value={formData.first_name}
                    onChange={(e) => setFormData({...formData, first_name: e.target.value})}
                    required
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Nom</label>
                  <input
                    type="text"
                    className="input"
                    value={formData.last_name}
                    onChange={(e) => setFormData({...formData, last_name: e.target.value})}
                    required
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Fonction</label>
                  <select
                    className="input"
                    value={formData.fonction}
                    onChange={(e) => setFormData({...formData, fonction: e.target.value})}
                  >
                    <option value="agent">Agent</option>
                    <option value="rh">RH</option>
                    <option value="admin">Administrateur</option>
                    <option value="technician">Technicien</option>
                    <option value="directeur">Directeur</option>
                    <option value="chef_service">Chef de service</option>
                    <option value="chef_section">Chef de section</option>
                  </select>
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Téléphone</label>
                  <input
                    type="text"
                    className="input"
                    value={formData.phone}
                    onChange={(e) => setFormData({...formData, phone: e.target.value})}
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">NIF (xxx-xxx-xxx-x)</label>
                  <input
                    type="text"
                    className="input"
                    value={formData.nif}
                    onChange={(e) => {
                      let value = e.target.value.replace(/\D/g, '');
                      if (value.length > 10) value = value.slice(0, 10);
                      if (value.length >= 3) value = value.slice(0, 3) + '-' + value.slice(3);
                      if (value.length >= 7) value = value.slice(0, 7) + '-' + value.slice(7);
                      if (value.length >= 11) value = value.slice(0, 11) + '-' + value.slice(11);
                      setFormData({...formData, nif: value});
                    }}
                    placeholder="xxx-xxx-xxx-x"
                    maxLength={12}
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">NINU (10 chiffres)</label>
                  <input
                    type="text"
                    className="input"
                    value={formData.ninu}
                    onChange={(e) => {
                      const value = e.target.value.replace(/\D/g, '');
                      if (value.length <= 10) {
                        setFormData({...formData, ninu: value});
                      }
                    }}
                    placeholder="xxxxxxxxxx"
                    maxLength={10}
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Direction</label>
                  <select
                    className="input"
                    value={formData.direction}
                    onChange={(e) => {
                      setFormData({...formData, direction: e.target.value, service: '', section: ''});
                      if (e.target.value) fetchServices(e.target.value);
                    }}
                  >
                    <option value="">Sélectionner</option>
                    {directions.map((d) => (
                      <option key={d.id} value={d.id}>{d.name}</option>
                    ))}
                  </select>
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Service</label>
                  <select
                    className="input"
                    value={formData.service}
                    onChange={(e) => {
                      setFormData({...formData, service: e.target.value, section: ''});
                      if (e.target.value) fetchSections(e.target.value);
                    }}
                    disabled={!formData.direction}
                  >
                    <option value="">Sélectionner</option>
                    {services.map((s) => (
                      <option key={s.id} value={s.id}>{s.name}</option>
                    ))}
                  </select>
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Section</label>
                  <select
                    className="input"
                    value={formData.section}
                    onChange={(e) => setFormData({...formData, section: e.target.value})}
                    disabled={!formData.service}
                  >
                    <option value="">Sélectionner</option>
                    {sections.map((s) => (
                      <option key={s.id} value={s.id}>{s.name}</option>
                    ))}
                  </select>
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Mot de passe {editingEmployee ? '(laisser vide pour garder)' : ''}</label>
                  <input
                    type="password"
                    className="input"
                    value={formData.password}
                    onChange={(e) => setFormData({...formData, password: e.target.value})}
                    required={!editingEmployee}
                  />
                </div>
              </div>
              <div className="flex justify-end gap-3 mt-6">
                <button
                  type="button"
                  onClick={() => { setShowForm(false); setEditingEmployee(null); setServices([]); setSections([]); }}
                  className="btn btn-secondary"
                >
                  Annuler
                </button>
                <button type="submit" className="btn btn-primary">
                  {editingEmployee ? 'Modifier' : 'Créer'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
