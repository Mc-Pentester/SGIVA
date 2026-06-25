import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';
import LanguageDetector from 'i18next-browser-languagedetector';

const resources = {
  fr: {
    translation: {
      nav: {
        dashboard: 'Tableau de bord',
        hr: 'Ressources Humaines',
        agriculture: 'Agriculture',
        infrastructure: 'Infrastructures',
        finance: 'Finances',
        transparency: 'Transparence',
        messaging: 'Messagerie',
        logout: 'Déconnexion',
      },
      dashboard: {
        title: 'Tableau de bord SGIVA',
        welcome: 'Bienvenue',
        modules: 'Modules',
        notifications: 'Notifications',
        search: 'Rechercher...',
      },
      transparency: {
        title: 'Portail de Transparence',
        reports: 'Rapports Publics',
        projects: 'Projets',
        feedback: 'Feedback Citoyen',
        submitFeedback: 'Soumettre un Feedback',
      },
      common: {
        loading: 'Chargement...',
        error: 'Erreur',
        save: 'Enregistrer',
        cancel: 'Annuler',
        delete: 'Supprimer',
        edit: 'Modifier',
        view: 'Voir',
        search: 'Rechercher',
        filter: 'Filtrer',
        export: 'Exporter',
        back: 'Retour',
        next: 'Suivant',
        previous: 'Précédent',
      },
    },
  },
  ht: {
    translation: {
      nav: {
        dashboard: 'Tablo bò',
        hr: 'Rèsou moun',
        agriculture: 'Agrikilti',
        infrastructure: 'Enfrastrikti',
        finance: 'Finans',
        transparency: 'Transparans',
        messaging: 'Mesaj',
        logout: 'Dekonekte',
      },
      dashboard: {
        title: 'Tablo bò SGIVA',
        welcome: 'Byenvini',
        modules: 'Modil',
        notifications: 'Notifikasyon',
        search: 'Chache...',
      },
      transparency: {
        title: 'Pòtal Transparans',
        reports: 'Rapò Piblik',
        projects: 'Pwojè',
        feedback: 'Feedback Sitwayen',
        submitFeedback: 'Soumet yon Feedback',
      },
      common: {
        loading: 'Chajman...',
        error: 'Erè',
        save: 'Anrejistre',
        cancel: 'Anile',
        delete: 'Efase',
        edit: 'Modifie',
        view: 'Wè',
        search: 'Chache',
        filter: 'Filtre',
        export: 'Ekspòte',
        back: 'Retounen',
        next: 'Pwochen',
        previous: 'Anvan',
      },
    },
  },
  en: {
    translation: {
      nav: {
        dashboard: 'Dashboard',
        hr: 'Human Resources',
        agriculture: 'Agriculture',
        infrastructure: 'Infrastructure',
        finance: 'Finance',
        transparency: 'Transparency',
        messaging: 'Messaging',
        logout: 'Logout',
      },
      dashboard: {
        title: 'SGIVA Dashboard',
        welcome: 'Welcome',
        modules: 'Modules',
        notifications: 'Notifications',
        search: 'Search...',
      },
      transparency: {
        title: 'Transparency Portal',
        reports: 'Public Reports',
        projects: 'Projects',
        feedback: 'Citizen Feedback',
        submitFeedback: 'Submit Feedback',
      },
      common: {
        loading: 'Loading...',
        error: 'Error',
        save: 'Save',
        cancel: 'Cancel',
        delete: 'Delete',
        edit: 'Edit',
        view: 'View',
        search: 'Search',
        filter: 'Filter',
        export: 'Export',
        back: 'Back',
        next: 'Next',
        previous: 'Previous',
      },
    },
  },
};

i18n
  .use(LanguageDetector)
  .use(initReactI18next)
  .init({
    resources,
    fallbackLng: 'fr',
    lng: 'fr',
    interpolation: {
      escapeValue: false,
    },
  });

export default i18n;
