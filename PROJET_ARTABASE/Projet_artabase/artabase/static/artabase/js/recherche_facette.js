document.addEventListener("DOMContentLoaded", function () {
    
    const togglers = document.querySelectorAll('.facette-toggler');
    togglers.forEach(toggler => {
        toggler.addEventListener('click', function() {
            const parentLi = this.parentElement;
            const subList = parentLi.querySelector('ul');
            if (subList) {
                subList.classList.toggle('nested-active');
                this.textContent = subList.classList.contains('nested-active') ? '▶' : '▼';
            }
        });
    });

    const autoSubmitCheckboxes = document.querySelectorAll('.auto-submit');
    const filterForm = document.getElementById('filterForm');
    
    if (filterForm) {
        autoSubmitCheckboxes.forEach(checkbox => {
            checkbox.addEventListener('change', () => {
                filterForm.submit();
            });
        });
    }
});
