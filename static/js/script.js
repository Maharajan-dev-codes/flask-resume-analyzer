// Basic JavaScript for additional interactivity
document.addEventListener('DOMContentLoaded', function() {
    // Add close buttons to all alerts for manual dismissal
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function(alert) {
        // Only add close button if it doesn't already have one
        if (!alert.querySelector('.btn-close')) {
            const closeButton = document.createElement('button');
            closeButton.type = 'button';
            closeButton.className = 'btn-close';
            closeButton.setAttribute('data-bs-dismiss', 'alert');
            closeButton.setAttribute('aria-label', 'Close');
            alert.appendChild(closeButton);
        }
    });
    
    // Optional: Auto-dismiss only flash messages (not analysis results) after 5 seconds
    setTimeout(function() {
        const flashAlerts = document.querySelectorAll('.alert:not(.card-body .alert)');
        flashAlerts.forEach(function(alert) {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        });
    }, 5000);
});