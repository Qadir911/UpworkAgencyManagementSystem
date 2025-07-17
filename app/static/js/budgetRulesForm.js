document.addEventListener('DOMContentLoaded',function(){

    const form = document.querySelector('form');
    const fields = [
        'client_rating_threshold',
        'connects',
        'min_hourly_rate',
        'max_budget',
        'category',
        'client_type',
        'status',
        'billing_type',
        'client_payment_history'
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
        const client_rating_threshold = document.getElementById('client_rating_threshold').value.trim();
        const connects = document.getElementById('connects').value.trim();
        const category = document.getElementById('category').value.trim();
        const min_hourly_rate = document.getElementById('min_hourly_rate').value.trim();
        const max_budget = document.getElementById('max_budget').value.trim();
        const client_type = document.getElementById('client_type').value.trim();
        const status = document.getElementById('status').value.trim();
        const billing_type = document.getElementById('billing_type').value.trim();
        const client_payment_history = document.getElementById('client_payment_history').value.trim();

       
        const rating = parseFloat(client_rating_threshold);
        if (isNaN(rating) || rating <= 0 || rating > 5.1) {
            document.getElementById('client_rating_threshold_error').textContent = 'Client rating must be between 0 and 5';
            valid = false;
        }
        else{
            document.getElementById('client_rating_threshold_error').textContent = '';
        }


        if(category== ''){
            document.getElementById('category_error').textContent = 'Category is Required';
            valid = false;
        }
        else{
            document.getElementById('category_error').textContent = '';
        }

         if(min_hourly_rate && parseFloat(min_hourly_rate)<=0){
            document.getElementById('min_hourly_rate_error').textContent = 'Minimum Hourly Rate must be greater than 0';
            valid = false;
        }
        else{
            document.getElementById('min_hourly_rate_error').textContent = '';
        }

        if(!max_budget || parseFloat(max_budget) <= 0){
            document.getElementById('max_budget_error').textContent = 'Maximum budget is Required';
            valid = false;
        }
        else{
            document.getElementById('max_budget_error').textContent = '';
        }

        if(!max_budget || parseFloat(max_budget) <= 0){
            document.getElementById('max_budget_error').textContent = 'Maximum budget is Required';
            valid = false;
        }
        else{
            document.getElementById('max_budget_error').textContent = '';
        }

         if( !isNaN(parseFloat(client_payment_history)) && parseFloat(client_payment_history) <= 0){
            document.getElementById('client_payment_history_error').textContent = 'Payment must not be less than 0';
            valid = false;
        }
        else{
            document.getElementById('client_payment_history_error').textContent = '';
        }
        

        if(status ==''){
            document.getElementById('status_error').textContent = 'Status is required';
            valid = false;
        }
        else{
            document.getElementById('status_error').textContent = '';
        }

        if(billing_type ==''){
            document.getElementById('billing_type_error').textContent = 'Billing Type is required';
            valid = false;
        }
        else{
            document.getElementById('billing_type_error').textContent = '';
        }

        console.log(valid,"valid");
        if(!valid){
            event.preventDefault();
        }
    })


})