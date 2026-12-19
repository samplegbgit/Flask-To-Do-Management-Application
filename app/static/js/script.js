
console.log("To-Do App Javascript loaded");

document.addEventListener("DOMContentLoaded", function () {

    const clearForm = document.getElementById("clear-form");

    if (clearForm) {

        clearForm.addEventListener("submit", function (event) {

            const confirmed = confirm(
                "Are you sure you want to delete all tasks?"
            );

            if (!confirmed) {
                event.preventDefault();
            }

        });

    }

});

