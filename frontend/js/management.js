// js/management.js

document.addEventListener('DOMContentLoaded', () => {
    const page = window.location.pathname.split('/').pop();

    // --- Logique de déconnexion (commune) ---
    const logoutButton = document.getElementById('logoutButton');
    if (logoutButton) {
        logoutButton.addEventListener('click', (e) => {
            e.preventDefault();
            localStorage.clear();
            window.location.href = 'index.html';
        });
    }

    // --- Logique pour profile-patient.html ---
    if (page === 'profile-patient.html') {
        // TODO: Remplacer par un appel GET à /users/me
        document.getElementById('profile-name').value = "Nom du Patient (Exemple)";
        document.getElementById('profile-email').value = "patient@email.com";
        
        document.getElementById('profile-patient-form').addEventListener('submit', (e) => {
            e.preventDefault();
            // TODO: Logique de soumission à votre API (PATCH /users/me)
            alert('Profil patient mis à jour ! (simulation)');
        });
    }

    // --- Logique pour profile-practitioner.html ---
    if (page === 'profile-practitioner.html') {
        // TODO: Remplacer par un appel GET à /users/me ou /practitioners/me
        document.getElementById('profile-name').value = "Dr. Praticien (Exemple)";
        document.getElementById('profile-email').value = "praticien@email.com";
        document.getElementById('profile-phone').value = "01 23 45 67 89";
        document.getElementById('profile-address').value = "123 Rue de la Santé, 75001 Paris";
        document.getElementById('profile-languages').value = "Français, Anglais";
        document.getElementById('profile-bio').value = "Spécialiste avec 10 ans d'expérience...";
        
        document.getElementById('profile-practitioner-form').addEventListener('submit', (e) => {
            e.preventDefault();
            // TODO: Logique de soumission à votre API (PATCH /practitioners/me)
            alert('Profil praticien mis à jour ! (simulation)');
        });

        // Prévisualisation de la photo
        const photoUpload = document.getElementById('profile-photo-upload');
        const photoPreview = document.getElementById('profile-photo-preview');
        photoUpload.addEventListener('change', () => {
            const file = photoUpload.files[0];
            if (file) {
                photoPreview.src = URL.createObjectURL(file);
            }
        });
    }

    // --- Logiques pour les autres pages (schedule, patients, etc.) ---
    // ... (code existant pour les autres pages)
});
