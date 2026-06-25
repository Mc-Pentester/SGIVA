import { useTranslation } from 'react-i18next';
import { useAuth } from '@/contexts/AuthContext';
import { useEffect, useState } from 'react';
import { 
  Users, 
  Sprout, 
  Building2, 
  DollarSign, 
  FileText, 
  TrendingUp,
  AlertCircle
} from 'lucide-react';
import { Link } from 'react-router-dom';
import api from '@/lib/api';

interface DashboardStats {
  active_projects: number;
  completed_projects: number;
  active_campaigns: number;
  total_activities: number;
  pending_activities: number;
  total_infrastructures: number;
  maintenance_required: number;
  total_users: number;
  published_reports: number;
}

export default function DashboardPage() {
  const { t } = useTranslation();
  const { user } = useAuth();
  const [stats, setStats] = useState<DashboardStats | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardStats();
  }, []);

  const fetchDashboardStats = async () => {
    try {
      const response = await api.get('/transparency/public-dashboard/');
      setStats(response.data);
    } catch (error) {
      console.error('Failed to fetch dashboard stats:', error);
    } finally {
      setLoading(false);
    }
  };

  const modules = [
    {
      name: t('nav.hr'),
      description: 'Gestion des employés, pointages, évaluations',
      icon: Users,
      color: 'bg-blue-500',
      href: '/hr',
    },
    {
      name: t('nav.agriculture'),
      description: 'Campagnes, activités, rendements',
      icon: Sprout,
      color: 'bg-green-500',
      href: '/agriculture',
    },
    {
      name: t('nav.infrastructure'),
      description: 'Canaux, stations, maintenance',
      icon: Building2,
      color: 'bg-orange-500',
      href: '/infrastructure',
    },
    {
      name: t('nav.finance'),
      description: 'Budget, dépenses, rapports',
      icon: DollarSign,
      color: 'bg-purple-500',
      href: '/finance',
    },
    {
      name: t('nav.transparency'),
      description: 'Rapports publics, projets',
      icon: FileText,
      color: 'bg-teal-500',
      href: '/transparency',
    },
  ];

  const statsData = stats ? [
    { name: 'Projets actifs', value: stats.active_projects, change: '', icon: TrendingUp },
    { name: 'Campagnes actives', value: stats.active_campaigns, change: '', icon: Sprout },
    { name: 'Maintenance requise', value: stats.maintenance_required, change: '', icon: AlertCircle },
    { name: 'Total utilisateurs', value: stats.total_users, change: '', icon: Users },
  ] : [];

  return (
    <div className="space-y-6">
      {/* Welcome */}
      <div className="card">
        <h1 className="text-2xl font-bold text-gray-900">
          {t('dashboard.welcome')}, {user?.first_name}!
        </h1>
        <p className="text-gray-600 mt-2">
          Voici un aperçu de votre tableau de bord SGIVA
        </p>
      </div>

      {/* Stats */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {loading ? (
          <p>Chargement...</p>
        ) : (
          statsData.map((stat) => {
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
          })
        )}
      </div>

      {/* Modules */}
      <div>
        <h2 className="text-lg font-semibold text-gray-900 mb-4">{t('dashboard.modules')}</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {modules.map((module) => {
            const Icon = module.icon;
            return (
              <Link
                key={module.name}
                to={module.href}
                className="card hover:shadow-lg transition-shadow cursor-pointer"
              >
                <div className={`p-4 ${module.color} rounded-lg mb-4`}>
                  <Icon className="h-8 w-8 text-white" />
                </div>
                <h3 className="text-lg font-semibold text-gray-900">{module.name}</h3>
                <p className="text-gray-600 mt-2">{module.description}</p>
              </Link>
            );
          })}
        </div>
      </div>

      {/* Recent Activity */}
      <div className="card">
        <h2 className="text-lg font-semibold text-gray-900 mb-4">Activité récente</h2>
        <div className="space-y-4">
          <div className="flex items-start gap-4 p-4 bg-gray-50 rounded-lg">
            <div className="p-2 bg-blue-100 rounded-lg">
              <FileText className="h-5 w-5 text-blue-600" />
            </div>
            <div className="flex-1">
              <p className="font-medium text-gray-900">Nouveau rapport publié</p>
              <p className="text-sm text-gray-600 mt-1">Rapport trimestriel Q2 2024</p>
              <p className="text-xs text-gray-500 mt-1">Il y a 2 heures</p>
            </div>
          </div>
          <div className="flex items-start gap-4 p-4 bg-gray-50 rounded-lg">
            <div className="p-2 bg-orange-100 rounded-lg">
              <AlertCircle className="h-5 w-5 text-orange-600" />
            </div>
            <div className="flex-1">
              <p className="font-medium text-gray-900">Alerte infrastructure</p>
              <p className="text-sm text-gray-600 mt-1">Station de pompage #3 - Maintenance requise</p>
              <p className="text-xs text-gray-500 mt-1">Il y a 5 heures</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
