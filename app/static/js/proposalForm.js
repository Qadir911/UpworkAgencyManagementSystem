document.addEventListener('DOMContentLoaded',function(){
    const form = document.querySelector('form');
    const fields = [
         'owner_email',
         'job_id',
         'date',
         'content',
         'acceptance_status'
    ]

    fields.forEach(field=>{
        const input = document.getElementById(field);
        const error = document.getElementById(`${field}_error`);

        if(input && error){
            input.addEventListener('input',function(){
                error.textContent = ''
            })
        }
    })

    form.addEventListener('htmx:configRequest',function(event){

        let valid = true;

        //getting form values
        const owner_email = document.getElementById('owner_email').value.trim();
        const job_id = document.getElementById('job_id').value.trim();
        const date = document.getElementById('date').value.trim();
        const content = document.getElementById('content').value.trim();
        const acceptance_status = document.getElementById('acceptance_status').value.trim();

        const emailPatternRegex = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;

        //owner_email validation
        if(owner_email == ''){
            document.getElementById('owner_email_error').textContent = 'Owner email is required';
            valid = false;
        }
        else if(!emailPatternRegex.test(owner_email)){
            document.getElementById('owner_email_error').textContent = 'Owner email must be of a valid format';
            valid = false;
        }
        else{
            document.getElementById('owner_email_error').textContent = '';
        }

        //job_id validation
        if(job_id == ''){
            document.getElementById('job_id_error').textContent = 'Job ID is required';
            valid = false;
        }
        else{
            document.getElementById('job_id_error').textContent = '';
        }

        //date validation
        if(date == ''){
            document.getElementById('date_error').textContent = 'Date is Required';
            valid = false;
        }
        else{
            document.getElementById('date_error').textContent = '';
        }

        if(content == ''){
            document.getElementById('content_error').textContent = 'Content is Required';
            valid = false;
        }
        else{
            document.getElementById('content_error').textContent = '';
        }

         if(acceptance_status == ''){
            document.getElementById('acceptance_status_error').textContent = 'Acceptance Status is Required';
            valid = false;
        }
        else{
            document.getElementById('acceptance_status_error').textContent = '';
        }

        console.log(valid,"valid");
        if(!valid){
            event.preventDefault();
        }
    })


})