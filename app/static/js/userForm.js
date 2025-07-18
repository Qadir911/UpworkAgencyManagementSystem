document.addEventListener('DOMContentLoaded',function(){
    form = document.querySelector('form');
    const fields = [
         'first_name',
         'last_name',
         'email',
         'contact',
         'upwork_profile',
         'title',
         'hourly_rate',
         'milestone_rate',
         'connects_balance',
         'manager_email',
         'password'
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
        const first_name = document.getElementById('first_name').value.trim();
        const last_name = document.getElementById('last_name').value.trim();
        const contact = document.getElementById('contact').value.trim();
        const email = document.getElementById('email').value.trim();
        const upwork_profile = document.getElementById('upwork_profile').value.trim();
        const title = document.getElementById('title').value.trim();
        const hourly_rate = document.getElementById('hourly_rate').value;
        const milestone_rate = document.getElementById('milestone_rate').value;
        const connects_balance = document.getElementById('connects_balance').value;
        const manager_email = document.getElementById('manager_email').value;
        const role = document.getElementById('role').value;
        const password = document.getElementById('password').value;

        const numberPatternRegex = /\d/;
        const emailPatternRegex = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;
        const contactPatternRegex = /\d{11}/;

        //first_name validation
        if(first_name == ''){
            document.getElementById('first_name_error').textContent = 'First Name is required';
            valid = false;
        }
        else if(numberPatternRegex.test(first_name)){
            document.getElementById('first_name_error').textContent = 'First Name must not contain any digits';
            valid = false;
        }
        else{
            document.getElementById('first_name_error').textContent = '';
        }

        //last_name validation
        if(last_name == ''){
            document.getElementById('last_name_error').textContent = 'Last Name is required';
            valid = false;
        }
        else if(numberPatternRegex.test(last_name)){
            document.getElementById('last_name_error').textContent = 'Last Name must not contain any digits';
            valid = false;
        }
        else{
            document.getElementById('last_name_error').textContent = '';
        }

        //email validation
        if(email == ''){
            document.getElementById('email_error').textContent = 'Email is required';
            valid = false;
        }
        else if(!emailPatternRegex.test(email)){
            document.getElementById('email_error').textContent = 'Email must contain a valid format';
            valid = false;
        }
        else{
            document.getElementById('email_error').textContent = '';
        }


        //contact validation
    
        if(!contactPatternRegex.test(contact)){
            document.getElementById('contact_error').textContent = 'Phone number must contain 11 digits';
            valid = false;
        }
        else{
            document.getElementById('contact_error').textContent = '';
        }

        //upwork_profile validation
        if(upwork_profile == ''){
            document.getElementById('upwork_profile_error').textContent = 'Upwork Profile is required';
            valid = false;
        }
        else{
            document.getElementById('upwork_profile_error').textContent = '';
        }

        //title validation
        if(title == ''){
            document.getElementById('title_error').textContent = 'Title is required';
            valid = false;
        }
        else if(numberPatternRegex.test(title)){
            document.getElementById('title_error').textContent = 'Title must not contain any digits';
            valid = false;
        }
        else{
            document.getElementById('title_error').textContent = '';
        }

        //hourly_rate validation
        if(hourly_rate && parseFloat(hourly_rate) <=0){
            document.getElementById('hourly_rate_error').textContent = 'Hourly rate is required';
            valid = false;
        }
        else{
            document.getElementById('hourly_rate_error').textContent = '';
        }

        //mileston_rate validation
        if(parseFloat(milestone_rate) <=0){
            document.getElementById('milestone_rate_error').textContent = 'Milestone rate is required';
            valid = false;
        }
        else{
            document.getElementById('milestone_rate_error').textContent = '';
        }

        //connects_balance validation
        if(parseInt(connects_balance) <=0){
            document.getElementById('connects_balance_error').textContent = 'Connects Balance is required';
            valid = false;
        }
        else{
            document.getElementById('connects_balance_error').textContent = '';
        }


        //role
        if(role==''){
            document.getElementById('role_error').textContent = 'Role is required';
            valid = false;
        }
        else{
            document.getElementById('role_error').textContent = '';
        }

        const passwordInput = document.getElementById('password');
        if (passwordInput && passwordInput.offsetParent !== null && passwordInput.value.trim() === '') {
            document.getElementById('password_error').textContent = 'Password is required';
            valid = false;
        }


        console.log(valid,"valid");
        if(!valid){
            event.preventDefault();
        }
    })

    let button = document.getElementById("statusButton")
    let status = document.getElementById('status')

    button.addEventListener('click',function(event){
        event.preventDefault()

        if(status.value == 'Active'){
            status.value = 'Inactive';
            button.textContent = 'Activate';
        }
        else{
            status.value = 'Active';
            button.textContent = 'Deactivate';
        }
    })


})

