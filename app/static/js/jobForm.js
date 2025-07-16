document.addEventListener('DOMContentLoaded',function(){

    form = document.querySelector('form');
    const fields = [
        'title',
        'description',
        'deadline',
        'date_posted',
        'connects_required',
        'category',
        'skills_requested',
        'stage',
        'expected_cost',
        'expected_earning',
        'client_rating',
        'feasibility_score',
        'link',
        'status'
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
        const title = document.getElementById('title').value.trim();
        const description = document.getElementById('description').value.trim();
        const connects_required = parseInt(document.getElementById('connects_required').value.trim());
        const expected_cost = parseFloat(document.getElementById('expected_cost').value.trim());
        const expected_earning = parseFloat(document.getElementById('expected_earning').value.trim());
        const client_rating = parseFloat(document.getElementById('client_rating').value.trim());
        const feasibility_score = parseFloat(document.getElementById('feasibility_score').value.trim());
        const status = document.getElementById('status').value.trim();
        const link = document.getElementById('link').value.trim();

        const urlRegexPattern = /(https:\/\/www\.|http:\/\/www\.|https:\/\/|http:\/\/)?[a-zA-Z0-9]{2,}(\.[a-zA-Z0-9]{2,})(\.[a-zA-Z0-9]{2,})?\/[a-zA-Z0-9]{2,}/

        if(title == ''){
            document.getElementById('title_error').textContent = 'Title is required';
            valid = false;
        }
        else{
            document.getElementById('title_error').textContent = '';
        }


        if(description == ''){
            document.getElementById('description_error').textContent = 'Description is required';
            valid = false;
        }
        else{
            document.getElementById('description_error').textContent = '';
        }

        if(connects_required && connects_required < 0){
            document.getElementById('connects_required_error').textContent = 'Connects must not be less than 0';
            valid = false;
        }
        else{
            document.getElementById('connects_required_error').textContent = '';
        }


        if(expected_cost && expected_cost < 0){
            document.getElementById('expected_cost_error').textContent = 'Expected Cost must not be less than 0';
            valid = false;
        }
        else{
            document.getElementById('expected_cost_error').textContent = '';
        }

        if(expected_earning && expected_earning<0){
            document.getElementById('expected_earning_error').textContent = 'Expected Earning is Required';
            valid = false;
        }
        else{
            document.getElementById('expected_earning_error').textContent = '';
        }

        if( !NaN(client_rating) &&  (client_rating > 5 || client_rating<0)){
            document.getElementById('client_rating_error').textContent = 'Client Ratings must not be above 5 or less than 0';
            valid = false;
        }
        else{
            document.getElementById('client_rating_error').textContent = '';
        }

        if(feasibility_score && feasibility_score<0){
            document.getElementById('feasibility_score_error').textContent = 'Feasibility score should not be less than 0';
            valid = false;
        }
        else{
            document.getElementById('feasibility_score_error').textContent = '';
        }

        if(status == ''){
            document.getElementById('status_error').textContent = 'Status is required';
            valid = false;
        }
        else{
            document.getElementById('status_error').textContent = '';
        }

        if(link && !urlRegexPattern.test(link)){
            document.getElementById('link_error').textContent = 'Link must be of a valid format';
            valid = false;
        }
        else{
            document.getElementById('link_error').textContent = '';
            
        }

        console.log(valid,"valid");
        if(!valid){
            event.preventDefault();
        }
    })


})