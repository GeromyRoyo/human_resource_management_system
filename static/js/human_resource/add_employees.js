// Show/hide the "Add employee" dialog on the HR employees page.
var dialog = document.getElementById('add-employee-dialog');
var openButton = document.getElementById('add-employee-btn');
var closeButton = document.getElementById('add-employee-close');
var cancelButton = document.getElementById('add-employee-cancel');

if (dialog && openButton) {
    openButton.addEventListener('click', function () {
        dialog.showModal();
    });
}

if (dialog && closeButton) {
    closeButton.addEventListener('click', function () {
        dialog.close();
    });
}

if (dialog && cancelButton) {
    cancelButton.addEventListener('click', function () {
        dialog.close();
    });
}

// Clicking the dark backdrop (outside the dialog box) also closes it.
// Pressing Esc closes a modal dialog by default.
if (dialog) {
    dialog.addEventListener('click', function (event) {
        if (event.target === dialog) {
            dialog.close();
        }
    });
}
