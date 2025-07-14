document.addEventListener('DOMContentLoaded',function(){
    form = document.querySelector('form');
    const fields = [
         'job_id',
         'created_datetime',
         'priority',
         'assigned_to_email',
         'description',
         'status',
         'deadline_datetime',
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

    form.addEventListener('htmx:beforeRequest',function(event){

        let valid = true;

        //getting form values
        const status = document.getElementById('status').value.trim();
        const deadline_datetime = document.getElementById('deadline_datetime').value.trim();
        const job_id = document.getElementById('job_id').value.trim();
        const priority = document.getElementById('priority').value.trim();
        const assigned_to_email = document.getElementById('assigned_to_email').value.trim();
        const description = document.getElementById('description').value.trim();

        if(status == ''){
            document.getElementById('status_error').textContent = 'Status is required';
            valid = false;
        }
        else{
            document.getElementById('status_error').textContent = '';
        }

        
        if(deadline_datetime == ''){
            document.getElementById('deadline_datetime_error').textContent = 'Deadline date is required';
            valid = false;
        }
        else{
            document.getElementById('deadline_datetime_error').textContent = '';
        }

        if(description == ''){
            document.getElementById('description_error').textContent = 'Description is required';
            valid = false;
        }
        else{
            document.getElementById('description_error').textContent = '';
        }

        if(job_id == ''){
            document.getElementById('job_id_error').textContent = 'Job is required';
            valid = false;
        }
        else{
            document.getElementById('job_id_error').textContent = '';
        }


        if(priority == ''){
            document.getElementById('priority_error').textContent = 'Priority is Required';
            valid = false;
        }
        else{
            document.getElementById('priority_error').textContent = '';
        }

         if(assigned_to_email == ''){
            document.getElementById('assigned_to_email_error').textContent = 'Assignment is Required';
            valid = false;
        }
        else{
            document.getElementById('assigned_to_email_error').textContent = '';
        }


        console.log(valid,"valid");
        if(!valid){
            event.preventDefault();
        }
    })


})