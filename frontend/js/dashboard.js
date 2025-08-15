// js/dashboard.js

document.addEventListener('DOMContentLoaded', () => {
    // ... (code de déconnexion et Gemini existant)

    // --- Logique pour la gestion des RDV (annulation/modification) ---
    const cancelModal = document.getElementById('cancelModal');
    let appointmentIdToCancel = null;
    if(cancelModal) {
        cancelModal.addEventListener('show.bs.modal', (event) => {
            appointmentIdToCancel = event.relatedTarget.getAttribute('data-appointment-id');
        });
        
        document.getElementById('confirm-cancel-button').addEventListener('click', () => {
            // TODO: Remplacer par un appel DELETE à /api/appointments/{appointmentIdToCancel}
            console.log(`Annulation du RDV ${appointmentIdToCancel}`);
            document.getElementById(`appointment-${appointmentIdToCancel}`).remove();
            bootstrap.Modal.getInstance(cancelModal).hide();
            alert('Rendez-vous annulé.');
        });
    }
    
    const rescheduleModal = document.getElementById('rescheduleModal');
    if(rescheduleModal) {
        rescheduleModal.addEventListener('show.bs.modal', (event) => {
            // Logique pour charger le calendrier de replanification
            // C'est une version simplifiée de la logique de booking.js
            // TODO: Charger les vraies disponibilités du praticien
            const loader = document.getElementById('reschedule-loader');
            const content = document.getElementById('reschedule-content');
            loader.classList.remove('d-none');
            content.classList.add('d-none');
            setTimeout(() => {
                document.getElementById('reschedule-calendar-container').innerHTML = '<p>Calendrier de replanification ici...</p>';
                document.getElementById('reschedule-time-slots-container').innerHTML = '<p>Créneaux de replanification ici...</p>';
                loader.classList.add('d-none');
                content.classList.remove('d-none');
            }, 500);
        });
    }
});
