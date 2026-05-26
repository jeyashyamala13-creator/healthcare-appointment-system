document.addEventListener("DOMContentLoaded", () => {
    // --- Mobile Sidebar Menu Logic ---
    const hamburgerBtn = document.getElementById("hamburgerBtn");
    const closeSidebarBtn = document.getElementById("closeSidebarBtn");
    const mobileSidebar = document.getElementById("mobileSidebar");
    const mobileOverlay = document.getElementById("mobileOverlay");

    function openMenu() {
        mobileSidebar.classList.add("active");
        mobileOverlay.classList.add("active");
        document.body.style.overflow = "hidden"; // Prevents background scrolling when menu is open
    }

    function closeMenu() {
        mobileSidebar.classList.remove("active");
        mobileOverlay.classList.remove("active");
        document.body.style.overflow = "auto";
    }

    if(hamburgerBtn) {
        hamburgerBtn.addEventListener("click", openMenu);
    }
    
    if(closeSidebarBtn) {
        closeSidebarBtn.addEventListener("click", closeMenu);
    }
    
    if(mobileOverlay) {
        // Clicking anywhere on the blurred background closes the menu
        mobileOverlay.addEventListener("click", closeMenu);
    }

    // --- Auto-Dismiss Django Messages ---
    // Closes success/error alerts automatically after 5 seconds
    setTimeout(() => {
        const alerts = document.querySelectorAll('.alert:not(.alert-danger)'); // Keep errors open, close others
        alerts.forEach(alert => {
            let bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        });
    }, 5000);
});