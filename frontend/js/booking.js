// js/booking.js

document.addEventListener('DOMContentLoaded', () => {
    // --- Données Mock (à remplacer par des appels API) ---
    const practitioners = [
        { id: 1, name: 'Dr. Alain Martin', specialty: 'Cardiologie', photo: 'https://placehold.co/100x100/007BFF/FFFFFF?text=AM' },
        { id: 2, name: 'Dr. Sophie Dubois', specialty: 'Dermatologie', photo: 'https://placehold.co/100x100/6f42c1/FFFFFF?text=SD' },
        { id: 3, name: 'Dr. Luc Bernard', specialty: 'Médecine Générale', photo: 'https://placehold.co/100x100/28a745/FFFFFF?text=LB' },
        { id: 4, name: 'Dr. Hélène Petit', specialty: 'Pédiatrie', photo: 'https://placehold.co/100x100/fd7e14/FFFFFF?text=HP' },
        { id: 5, name: 'Dr. Marc Leroy', specialty: 'Ophtalmologie', photo: 'https://placehold.co/100x100/17a2b8/FFFFFF?text=ML' },
        { id: 6, name: 'Dr. Isabelle Moreau', specialty: 'Médecine Générale', photo: 'https://placehold.co/100x100/20c997/FFFFFF?text=IM' }
    ];

    const practitionerListContainer = document.getElementById('practitioner-list');
    const searchInput = document.getElementById('search-practitioner');
    const specialtyFilter = document.getElementById('filter-specialty');

    // --- Affichage des praticiens ---
    function renderPractitioners(list) {
        practitionerListContainer.innerHTML = '';
        if (list.length === 0) {
            practitionerListContainer.innerHTML = '<p class="text-center text-muted">Aucun praticien ne correspond à votre recherche.</p>';
            return;
        }
        list.forEach(p => {
            const card = `
                <div class="col-md-6 col-lg-4 mb-4">
                    <div class="card h-100 text-center shadow-sm dashboard-card">
                        <div class="card-body">
                            <img src="${p.photo}" alt="Photo de ${p.name}" class="rounded-circle mb-3" width="100" height="100" style="object-fit: cover;">
                            <h5 class="card-title">${p.name}</h5>
                            <p class="text-muted">${p.specialty}</p>
                            <button class="btn btn-primary" data-bs-toggle="modal" data-bs-target="#bookingModal" data-practitioner-id="${p.id}" data-practitioner-name="${p.name}">
                                <i class="bi bi-calendar-plus me-2"></i>Voir les disponibilités
                            </button>
                        </div>
                    </div>
                </div>
            `;
            practitionerListContainer.innerHTML += card;
        });
    }

    // --- Filtrage et recherche ---
    function filterAndRender() {
        const searchTerm = searchInput.value.toLowerCase();
        const selectedSpecialty = specialtyFilter.value;
        
        const filteredList = practitioners.filter(p => {
            const nameMatch = p.name.toLowerCase().includes(searchTerm);
            const specialtyMatch = selectedSpecialty ? p.specialty === selectedSpecialty : true;
            return nameMatch && specialtyMatch;
        });
        
        renderPractitioners(filteredList);
    }

    searchInput.addEventListener('input', filterAndRender);
    specialtyFilter.addEventListener('change', filterAndRender);

    // --- Gestion du Modal de réservation ---
    const bookingModal = document.getElementById('bookingModal');
    if (bookingModal) {
        bookingModal.addEventListener('show.bs.modal', event => {
            const button = event.relatedTarget;
            const practitionerId = button.getAttribute('data-practitioner-id');
            const practitionerName = button.getAttribute('data-practitioner-name');
            
            document.getElementById('practitioner-name-in-modal').textContent = practitionerName;
            
            const loader = document.getElementById('booking-loader');
            const content = document.getElementById('booking-content');
            
            loader.classList.remove('d-none');
            content.classList.add('d-none');
            
            // Simuler un appel API pour récupérer les disponibilités
            setTimeout(() => {
                generateCalendar(practitionerId);
                loader.classList.add('d-none');
                content.classList.remove('d-none');
            }, 1000); // 1 seconde de chargement simulé
        });
    }

    // --- Génération du calendrier et des créneaux ---
    function generateCalendar(practitionerId) {
        const calendarContainer = document.getElementById('calendar-container');
        // Pour cet exemple, nous allons juste afficher les 7 prochains jours
        calendarContainer.innerHTML = '<h6>Prochains jours disponibles :</h6>';
        const daysContainer = document.createElement('div');
        daysContainer.className = 'd-flex justify-content-center flex-wrap';
        
        for (let i = 0; i < 7; i++) {
            const date = new Date();
            date.setDate(date.getDate() + i);
            
            // Simuler des jours non disponibles
            if (Math.random() > 0.3) { // 70% de chance d'être disponible
                const dayWrapper = document.createElement('div');
                dayWrapper.className = 'text-center p-2 m-1 border rounded-3 btn btn-outline-primary';
                dayWrapper.textContent = date.toLocaleDateString('fr-FR', { weekday: 'short', day: 'numeric', month: 'short' });
                dayWrapper.style.cursor = 'pointer';
                dayWrapper.onclick = () => {
                    document.querySelectorAll('.border.bg-primary').forEach(el => el.classList.remove('bg-primary', 'text-white'));
                    dayWrapper.classList.add('bg-primary', 'text-white');
                    generateTimeSlots(date, practitionerId);
                }
                daysContainer.appendChild(dayWrapper);
            }
        }
        calendarContainer.appendChild(daysContainer);
    }

    function generateTimeSlots(date, practitionerId) {
        const timeSlotsContainer = document.getElementById('time-slots-container');
        timeSlotsContainer.innerHTML = `<h6>Créneaux pour le ${date.toLocaleDateString('fr-FR', {dateStyle: 'full'})}</h6>`;
        const slotsWrapper = document.createElement('div');
        slotsWrapper.className = 'd-flex justify-content-center flex-wrap';

        // Simuler des créneaux horaires
        const times = ['09:00', '09:30', '10:00', '10:30', '11:00', '14:00', '14:30', '15:00', '16:30'];
        times.forEach(time => {
            if (Math.random() > 0.5) { // 50% de chance que le créneau soit libre
                const slot = document.createElement('button');
                slot.className = 'btn btn-success m-1';
                slot.textContent = time;
                slot.onclick = () => {
                    // TODO: Implémenter la logique de confirmation de réservation
                    if(confirm(`Confirmez-vous le rendez-vous le ${date.toLocaleDateString()} à ${time} ?`)) {
                        alert('Rendez-vous confirmé !');
                        const modalInstance = bootstrap.Modal.getInstance(bookingModal);
                        modalInstance.hide();
                        // Ici, vous feriez un appel POST à votre API pour sauvegarder le RDV
                    }
                }
                slotsWrapper.appendChild(slot);
            }
        });

        if (slotsWrapper.childElementCount === 0) {
            slotsWrapper.innerHTML = '<p class="text-muted">Aucun créneau disponible pour cette date.</p>';
        }

        timeSlotsContainer.appendChild(slotsWrapper);
    }


    // Affichage initial
    renderPractitioners(practitioners);
});
