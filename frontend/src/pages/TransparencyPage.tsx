import { useState, useEffect } from 'react';
import { useTranslation } from 'react-i18next';
import api from '@/lib/api';
import { Project, PublicReport } from '@/types';
import { FileText, Download, Send } from 'lucide-react';
import { formatDate } from '@/lib/utils';

export default function TransparencyPage() {
  const { t } = useTranslation();
  const [projects, setProjects] = useState<Project[]>([]);
  const [reports, setReports] = useState<PublicReport[]>([]);
  const [loading, setLoading] = useState(true);
  const [feedbackForm, setFeedbackForm] = useState({ name: '', email: '', message: '' });
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      const [projectsRes, reportsRes] = await Promise.all([
        api.get('/transparency/projects/'),
        api.get('/transparency/reports/'),
      ]);
      setProjects(projectsRes.data.results || projectsRes.data);
      setReports(reportsRes.data.results || reportsRes.data);
    } catch (error) {
      console.error('Error fetching data:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleFeedbackSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setSubmitting(true);
    try {
      await api.post('/transparency/feedback/', feedbackForm);
      setFeedbackForm({ name: '', email: '', message: '' });
      alert('Feedback envoyé avec succès!');
    } catch (error) {
      console.error('Error submitting feedback:', error);
      alert('Erreur lors de l\'envoi du feedback');
    } finally {
      setSubmitting(false);
    }
  };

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
        <h1 className="text-2xl font-bold text-gray-900">{t('transparency.title')}</h1>
      </div>

      {/* Projects */}
      <div className="card">
        <h2 className="text-lg font-semibold text-gray-900 mb-4">{t('transparency.projects')}</h2>
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead>
              <tr className="border-b border-gray-200">
                <th className="text-left py-3 px-4 font-medium text-gray-700">Nom</th>
                <th className="text-left py-3 px-4 font-medium text-gray-700">Statut</th>
                <th className="text-left py-3 px-4 font-medium text-gray-700">Budget</th>
                <th className="text-left py-3 px-4 font-medium text-gray-700">Progression</th>
                <th className="text-left py-3 px-4 font-medium text-gray-700">Responsable</th>
              </tr>
            </thead>
            <tbody>
              {projects.map((project) => (
                <tr key={project.id} className="border-b border-gray-100 hover:bg-gray-50">
                  <td className="py-3 px-4">
                    <div className="font-medium text-gray-900">{project.name}</div>
                    <div className="text-sm text-gray-600">{project.department}</div>
                  </td>
                  <td className="py-3 px-4">
                    <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                      project.status === 'active' ? 'bg-green-100 text-green-700' :
                      project.status === 'completed' ? 'bg-blue-100 text-blue-700' :
                      'bg-gray-100 text-gray-700'
                    }`}>
                      {project.status}
                    </span>
                  </td>
                  <td className="py-3 px-4">
                    {project.budget ? `${project.budget.toLocaleString()} HTG` : 'N/A'}
                  </td>
                  <td className="py-3 px-4">
                    <div className="flex items-center gap-2">
                      <div className="flex-1 bg-gray-200 rounded-full h-2">
                        <div
                          className="bg-primary-600 h-2 rounded-full"
                          style={{ width: `${project.progress_percentage}%` }}
                        ></div>
                      </div>
                      <span className="text-sm text-gray-600">{project.progress_percentage}%</span>
                    </div>
                  </td>
                  <td className="py-3 px-4 text-gray-600">{project.responsible}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Reports */}
      <div className="card">
        <h2 className="text-lg font-semibold text-gray-900 mb-4">{t('transparency.reports')}</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {reports.map((report) => (
            <div key={report.id} className="border border-gray-200 rounded-lg p-4 hover:shadow-md transition-shadow">
              <div className="flex items-start gap-3">
                <div className="p-2 bg-primary-100 rounded-lg">
                  <FileText className="h-5 w-5 text-primary-600" />
                </div>
                <div className="flex-1">
                  <h3 className="font-medium text-gray-900">{report.title}</h3>
                  <p className="text-sm text-gray-600 mt-1">{report.report_type}</p>
                  <p className="text-xs text-gray-500 mt-2">{formatDate(report.publication_date)}</p>
                </div>
              </div>
              <button className="mt-4 w-full flex items-center justify-center gap-2 btn btn-primary text-sm">
                <Download className="h-4 w-4" />
                Télécharger
              </button>
            </div>
          ))}
        </div>
      </div>

      {/* Feedback Form */}
      <div className="card">
        <h2 className="text-lg font-semibold text-gray-900 mb-4">{t('transparency.submitFeedback')}</h2>
        <form onSubmit={handleFeedbackSubmit} className="space-y-4">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Nom</label>
              <input 
                type="text" 
                className="input" 
                placeholder="Votre nom"
                value={feedbackForm.name}
                onChange={(e) => setFeedbackForm({...feedbackForm, name: e.target.value})}
                required
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Email</label>
              <input 
                type="email" 
                className="input" 
                placeholder="votre@email.com"
                value={feedbackForm.email}
                onChange={(e) => setFeedbackForm({...feedbackForm, email: e.target.value})}
                required
              />
            </div>
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Message</label>
            <textarea 
              className="input" 
              rows={4} 
              placeholder="Votre message..."
              value={feedbackForm.message}
              onChange={(e) => setFeedbackForm({...feedbackForm, message: e.target.value})}
              required
            ></textarea>
          </div>
          <button type="submit" className="btn btn-primary flex items-center gap-2" disabled={submitting}>
            <Send className="h-4 w-4" />
            {submitting ? 'Envoi...' : 'Envoyer'}
          </button>
        </form>
      </div>
    </div>
  );
}
