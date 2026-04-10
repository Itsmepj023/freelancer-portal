// JavaScript for Freelancer Portal

// Chatbot functionality
function toggleChatbot() {
    const container = document.getElementById('chatbot-container');
    const toggle = document.querySelector('.chatbot-toggle');
    
    if (container.style.display === 'block') {
        container.style.display = 'none';
        toggle.innerHTML = '<i class="fas fa-comments"></i>';
    } else {
        container.style.display = 'block';
        toggle.innerHTML = '<i class="fas fa-times"></i>';
        document.getElementById('chatbot-input').focus();
    }
}

function sendMessage() {
    const input = document.getElementById('chatbot-input');
    const messagesContainer = document.getElementById('chatbot-messages');
    
    if (input.value.trim() === '') return;
    
    // Add user message
    const userMessage = document.createElement('div');
    userMessage.className = 'user-message';
    userMessage.textContent = input.value;
    messagesContainer.appendChild(userMessage);
    
    const userInput = input.value.toLowerCase();
    input.value = '';
    
    // Simulate bot response (simple rule-based responses)
    setTimeout(() => {
        const botResponse = document.createElement('div');
        botResponse.className = 'bot-message';
        
        let response = getBotResponse(userInput);
        botResponse.textContent = response;
        messagesContainer.appendChild(botResponse);
        
        // Scroll to bottom
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }, 1000);
}

function handleChatInput(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
}

function getBotResponse(input) {
    // Simple rule-based responses
    if (input.includes('hello') || input.includes('hi')) {
        return 'Hello! How can I help you with the Freelancer Portal today?';
    } else if (input.includes('job')) {
        if (input.includes('find') || input.includes('search')) {
            return 'You can find jobs on the main job listing page. Use the search filters to narrow down your options.';
        } else if (input.includes('apply')) {
            return 'To apply for a job, click on any job listing and then click the "Apply for this Job" button. You\'ll need to submit a cover letter and your proposed rate.';
        } else if (input.includes('post')) {
            return 'To post a job, click the "Post New Job" button on the job listing page. Fill in all the required details and submit.';
        } else {
            return 'I can help you with finding jobs, applying for jobs, or posting new jobs. What would you like to know?';
        }
    } else if (input.includes('profile')) {
        return 'You can update your profile by clicking on your username in the top navigation and selecting "Profile". You can add your skills, experience, and contact information.';
    } else if (input.includes('register') || input.includes('sign up')) {
        return 'You can register for an account by clicking the "Register" button in the top navigation. Fill in your details and you\'ll be ready to start applying for jobs!';
    } else if (input.includes('login') || input.includes('sign in')) {
        return 'Click the "Login" button in the top navigation to sign in to your account.';
    } else if (input.includes('help')) {
        return 'I can help you with:\n• Finding and applying for jobs\n• Posting new jobs\n• Managing your profile\n• Registration and login\nWhat would you like help with?';
    } else {
        return 'I\'m here to help! You can ask me about jobs, applications, profiles, or getting started with the portal. Type "help" for more options.';
    }
}

// Form validation
document.addEventListener('DOMContentLoaded', function() {
    // Add bootstrap classes to form fields
    const formFields = document.querySelectorAll('input, textarea, select');
    formFields.forEach(function(field) {
        if (!field.classList.contains('form-control') && !field.classList.contains('form-select')) {
            if (field.tagName === 'SELECT') {
                field.classList.add('form-select');
            } else {
                field.classList.add('form-control');
            }
        }
    });
    
    // Auto-hide alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            alert.style.transition = 'opacity 0.5s';
            alert.style.opacity = '0';
            setTimeout(function() {
                alert.remove();
            }, 500);
        }, 5000);
    });
    
    // Smooth scroll for anchor links
    const anchorLinks = document.querySelectorAll('a[href^="#"]');
    anchorLinks.forEach(function(link) {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
    
    // Add loading state to forms
    const forms = document.querySelectorAll('form');
    forms.forEach(function(form) {
        form.addEventListener('submit', function(e) {
            const submitBtn = form.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Processing...';
            }
        });
    });
});

// Utility functions
function showLoading(element) {
    element.innerHTML = '<div class="spinner"></div>';
}

function hideLoading(element, originalContent) {
    element.innerHTML = originalContent;
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
    });
}

// Confirmation dialogs
function confirmDelete(message = 'Are you sure you want to delete this item?') {
    return confirm(message);
}

// Dynamic content loading (for future AJAX features)
function loadContent(url, targetElement) {
    fetch(url)
        .then(response => response.text())
        .then(html => {
            targetElement.innerHTML = html;
        })
        .catch(error => {
            console.error('Error loading content:', error);
            targetElement.innerHTML = '<div class="alert alert-danger">Error loading content. Please try again.</div>';
        });
}

// Form field validation on blur
document.addEventListener('DOMContentLoaded', function() {
    const requiredFields = document.querySelectorAll('[required]');
    requiredFields.forEach(function(field) {
        field.addEventListener('blur', function() {
            if (this.value.trim() === '') {
                this.classList.add('is-invalid');
            } else {
                this.classList.remove('is-invalid');
                this.classList.add('is-valid');
            }
        });
    });
});