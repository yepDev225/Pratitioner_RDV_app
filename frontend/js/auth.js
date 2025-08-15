// js/auth.js
const api_url = "http://127.0.0.1:8000"
document.addEventListener('DOMContentLoaded', () => {
    const loginForm = document.getElementById('loginForm');
    const registerForm = document.getElementById('registerForm');
    
    // Redirige si déjà connecté
    if (localStorage.getItem('accessToken') && (window.location.pathname.endsWith('index.html') || window.location.pathname.endsWith('register.html'))) {
        const role = localStorage.getItem('userRole');
        if (role === 'patient') {
            window.location.href = 'dashboard-patient.html';
        } else if (role === 'practitioner') {
            window.location.href = 'dashboard-practitioner.html';
        }
    }


    // --- Gestionnaire pour le formulaire de connexion ---
    if (loginForm) {
        loginForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const email = document.getElementById('email').value;
            const password = document.getElementById('password').value;
            const submitButton = loginForm.querySelector('button[type="submit"]');
            const spinner = submitButton.querySelector('.spinner-border');
            const errorMessageDiv = document.getElementById('error-message');

            spinner.classList.remove('d-none');
            submitButton.disabled = true;
            errorMessageDiv.classList.add('d-none');

            try {
                // TODO: Adapter l'endpoint de login
                const formData = new URLSearchParams();
                formData.append('username', email);
                formData.append('password', password);

                const response = await fetch(api_url+'/auth/token', {
                    method: 'POST',
                    body: formData,
                    headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
                });

                const data = await response.json();

                if (!response.ok) {
                    throw new Error(data.detail || "Email ou mot de passe incorrect.");
                }

                localStorage.setItem('accessToken', data.access_token);
                
                const roleResponse = await fetch(api_url+'/auth/me', {
                    headers:{
                        'Authorization': 'Bearer '+ localStorage.getItem('accessToken')
                    }
                })
                if (!roleResponse.ok) {
                    throw new Error("impossible de recuperer le role de l'utilisateur")
                }

                const userRole = await roleResponse.json() // Simulation simple
                localStorage.setItem('userRole', userRole);

                if (userRole === 'patient') {
                    window.location.href = 'dashboard-patient.html';
                } else {
                    window.location.href = 'dashboard-practitioner.html';
                }

            } catch (error) {
                errorMessageDiv.textContent = error.message;
                errorMessageDiv.classList.remove('d-none');
            } finally {
                spinner.classList.add('d-none');
                submitButton.disabled = false;
            }
        });
    }

    // --- Gestionnaire pour le formulaire d'inscription ---
    if (registerForm) {
        registerForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const fullName = document.getElementById('fullName').value;
            const email = document.getElementById('email').value;
            const password = document.getElementById('password').value;
            const role = document.getElementById('role').value;
            const submitButton = registerForm.querySelector('button[type="submit"]');
            const spinner = submitButton.querySelector('.spinner-border');
            const errorMessageDiv = document.getElementById('error-message');

            spinner.classList.remove('d-none');
            submitButton.disabled = true;
            errorMessageDiv.classList.add('d-none');

            try {
                // TODO: Adapter l'endpoint d'inscription
                const response = await fetch(api_url+'/auth/create_user', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        names: fullName,
                        email: email,
                        hashed_password: password,
                        role: role
                    })
                });

                const data = await response.json();

                if (!response.ok) {
                    throw new Error(data.detail || "Une erreur est survenue.");
                }

                alert('Inscription réussie ! Vous pouvez maintenant vous connecter.');
                window.location.href = 'index.html';

            } catch (error) {
                errorMessageDiv.textContent = error.message;
                errorMessageDiv.classList.remove('d-none');
            } finally {
                spinner.classList.add('d-none');
                submitButton.disabled = false;
            }
        });
    }
});
