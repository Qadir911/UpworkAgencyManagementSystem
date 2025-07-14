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
        const deadline = document.getElementById('deadline').value.trim();
        const date_posted = document.getElementById('date_posted').value.trim();
        const connects_required = parseInt(document.getElementById('connects_required').value.trim());
        const category = document.getElementById('category').value.trim();
        const skills_requested = document.getElementById('skills_requested').value.trim();
        const stage = document.getElementById('stage').value.trim();
        const expected_cost = parseFloat(document.getElementById('expected_cost').value.trim());
        const expected_earning = parseFloat(document.getElementById('expected_earning').value.trim());
        const client_rating = parseFloat(document.getElementById('client_rating').value.trim());
        const feasibility_score = parseFloat(document.getElementById('feasibility_score').value.trim());
        const link = document.getElementById('link').value.trim();
        const status = document.getElementById('status').value.trim();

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


        if(deadline == ''){
            document.getElementById('deadline_error').textContent = 'Deadline is Required';
            valid = false;
        }
        else{
            document.getElementById('deadline_error').textContent = '';
        }

         if(date_posted== ''){
            document.getElementById('date_posted_error').textContent = 'Date is Required';
            valid = false;
        }
        else{
            document.getElementById('date_posted_error').textContent = '';
        }

        if(connects_required < 0){
            document.getElementById('connects_required_error').textContent = 'Connects are Required';
            valid = false;
        }
        else{
            document.getElementById('connects_required_error').textContent = '';
        }

         if(category== ''){
            document.getElementById('category_error').textContent = 'Category is Required';
            valid = false;
        }
        else{
            document.getElementById('category_error').textContent = '';
        }

        if(skills_requested ==''){
            document.getElementById('skills_requested_error').textContent = 'Skills are Required';
            valid = false;
        }
        else{
            document.getElementById('skills_requested_error').textContent = '';
        }

        if(stage== ''){
            document.getElementById('stage_error').textContent = 'Stage is Required';
            valid = false;
        }
        else{
            document.getElementById('stage_error').textContent = '';
        }

        if(expected_cost <= 0){
            document.getElementById('expected_cost_error').textContent = 'Expected Costs are Required';
            valid = false;
        }
        else{
            document.getElementById('expected_cost_error').textContent = '';
        }

        if(expected_earning<0){
            document.getElementById('expected_earning_error').textContent = 'Expected Earning is Required';
            valid = false;
        }
        else{
            document.getElementById('expected_earning_error').textContent = '';
        }

        if( client_rating >= 9.99 && client_rating<0){
            document.getElementById('client_rating_error').textContent = 'Client Ratings are Required';
            valid = false;
        }
        else{
            document.getElementById('client_rating_error').textContent = '';
        }

        if(feasibility_score<0){
            document.getElementById('feasibility_score_error').textContent = 'Feasibility score is Required';
            valid = false;
        }
        else{
            document.getElementById('feasibility_score_error').textContent = '';
        }

        if(link==''){
            document.getElementById('link_error').textContent = 'Link is Required';
            valid = false;
        }
        else{
            document.getElementById('link_error').textContent = '';
        }

        if(status == ''){
            document.getElementById('status_error').textContent = 'Status is required';
            valid = false;
        }
        else{
            document.getElementById('status_error').textContent = '';
        }

        console.log(valid,"valid");
        if(!valid){
            event.preventDefault();
        }
    })


})