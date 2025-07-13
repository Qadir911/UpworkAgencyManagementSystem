document.addEventListener('DOMContentLoaded',function(){
    form = document.querySelector('form');
    const fields = [
         'skill_version',
         'category',
         'sub_category',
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
        const skill_version = document.getElementById('skill_version').value.trim();
        const category = document.getElementById('category').value.trim();
        const sub_category = document.getElementById('sub_category').value.trim();

        //skill_version validation
        if(skill_version == ''){
            document.getElementById('skill_version_error').textContent = 'Skill Version is required';
            valid = false;
        }
        else{
            document.getElementById('skill_version_error').textContent = '';
        }

        //category validation
        if(category == ''){
            document.getElementById('category_error').textContent = 'Category is required';
            valid = false;
        }
        else{
            document.getElementById('category_error').textContent = '';
        }

        //sub_category validation
        if(sub_category == ''){
            document.getElementById('sub_category_error').textContent = 'Sub Category is Required';
            valid = false;
        }
        else{
            document.getElementById('sub_category_error').textContent = '';
        }


        console.log(valid,"valid");
        if(!valid){
            event.preventDefault();
        }
    })


})