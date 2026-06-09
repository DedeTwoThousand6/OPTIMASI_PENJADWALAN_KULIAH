document.addEventListener("DOMContentLoaded", function() {
    const sidebarToggle = document.getElementById('sidebarCollapse');
    if(sidebarToggle) {
        sidebarToggle.addEventListener('click', function() {
            document.getElementById('sidebar').classList.toggle('toggled');
        });
    }
});

function showLoading() {
    document.getElementById('loading-overlay').classList.add('active');
}

function hideLoading() {
    document.getElementById('loading-overlay').classList.remove('active');
}

function showToast(title, message, isError=false) {
    const toastEl = document.getElementById('app-toast');
    const toast = new bootstrap.Toast(toastEl);
    document.getElementById('toast-title').innerText = title;
    document.getElementById('toast-body').innerText = message;
    if(isError) {
        toastEl.classList.remove('bg-success');
        toastEl.classList.add('bg-danger', 'text-white');
    } else {
        toastEl.classList.remove('bg-danger', 'text-white');
        toastEl.classList.add('bg-success', 'text-white');
    }
    toast.show();
}

function exportToPDF(elementId, filename) {
    const element = document.getElementById(elementId);
    if(!element) return;
    const opt = {
        margin:       0.5,
        filename:     filename,
        image:        { type: 'jpeg', quality: 0.98 },
        html2canvas:  { scale: 2 },
        jsPDF:        { unit: 'in', format: 'letter', orientation: 'landscape' }
    };
    html2pdf().set(opt).from(element).save();
}

function exportToExcel(elementId, filename) {
    const table = document.getElementById(elementId);
    if(!table) return;
    const wb = XLSX.utils.table_to_book(table, {sheet: "Schedule"});
    XLSX.writeFile(wb, filename);
}
