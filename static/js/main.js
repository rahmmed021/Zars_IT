// Zars IT - Custom Main JavaScript Document

document.addEventListener('DOMContentLoaded', function() {
    // 1. Sticky Navbar scroll effect
    const navbar = document.querySelector('.navbar-custom');
    
    function checkScroll() {
        if (window.scrollY > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    }

    if (navbar) {
        window.addEventListener('scroll', checkScroll);
        // Run once on load to ensure proper styling if page is loaded scrolled
        checkScroll();
    }

    // 2. Active URL Nav Highlighting
    const currentUrl = window.location.pathname;
    const navLinks = document.querySelectorAll('.navbar-custom .nav-link');
    
    navLinks.forEach(link => {
        const linkUrl = link.getAttribute('href');
        // Check if URL matches
        if (linkUrl === currentUrl || (currentUrl.startsWith(linkUrl) && linkUrl !== '/')) {
            link.classList.add('active');
        } else {
            link.classList.remove('active');
        }
    });

    // 3. Auto-dismiss alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert-dismissible');
    alerts.forEach(alert => {
        setTimeout(() => {
            // Check if bootstrap is active and has close trigger
            const closeBtn = alert.querySelector('.btn-close');
            if (closeBtn) {
                closeBtn.click();
            }
        }, 5000);
    });
});
