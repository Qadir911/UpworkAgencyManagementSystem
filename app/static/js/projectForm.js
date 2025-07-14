document.addEventListener('DOMContentLoaded', function () {
    form = document.querySelector('form');
    const fields = [
        'owner_email',
        'job_id',
        'title',
        'description',
    ]

    fields.forEach(field => {
        const input = document.getElementById(field);
        const error = document.getElementById(`${field}_error`);

        if (input && error) {
            input.addEventListener('input', function () {
                error.textContent = ''
            })
        }
    })

    form.addEventListener('htmx:configRequest', function (event) {

        let valid = true;

        //getting form values
        const owner_email = document.getElementById('owner_email').value.trim();
        const job_id = document.getElementById('job_id').value.trim();
        const title = document.getElementById('title').value.trim();
        const description = document.getElementById('description').value.trim();



        const numberPatternRegex = /\d/;
        const emailPatternRegex = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;
        const contactPatternRegex = /\d{11}/;

        //owner_email validation
        if (owner_email == '') {
            document.getElementById('owner_email_error').textContent = 'Owner Email is required';
            valid = false;
        }
        else if (!emailPatternRegex.test(owner_email)) {
            document.getElementById('owner_email_error').textContent = 'Owner Email must be of the correct format';
            valid = false;
        }
        else {
            document.getElementById('owner_email_error').textContent = '';
        }

        //job_id validation
        // if (job_id == '') {
        //     document.getElementById('job_id_error').textContent = 'Job Id is required';
        //     valid = false;
        // }
        // else if (numberPatternRegex.test(job_id)) {
        //     document.getElementById('job_id_error').textContent = 'Job Id must not contain any digits';
        //     valid = false;
        // }
        // else {
        //     document.getElementById('job_id_error').textContent = '';
        // }

        //title validation
        if (title == '') {
            document.getElementById('title_error').textContent = 'Title is required';
            valid = false;
        }
        else if (numberPatternRegex.test(title)) {
            document.getElementById('title_error').textContent = 'Tile must contain a valid format';
            valid = false;
        }
        else {
            document.getElementById('title_error').textContent = '';
        }

        //description validation
        if (description == '') {
            document.getElementById('description_error').textContent = 'Description is required';
            valid = false;
        }
        else {
            document.getElementById('description_error').textContent = '';
        }
        if (!valid) {
            event.preventDefault();
        }
    })
})