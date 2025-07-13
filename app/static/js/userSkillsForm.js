document.addEventListener('DOMContentLoaded',function(){
    form = document.querySelector('form');
    const fields = [
         'skill_version',
         'proficiency',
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
        const proficiency = document.getElementById('proficiency').value.trim();

        //skill_version validation
        if(skill_version == ''){
            document.getElementById('skill_version_error').textContent = 'Skill Version is required';
            valid = false;
        }
        else{
            document.getElementById('skill_version_error').textContent = '';
        }

        //category validation
        if(proficiency == ''){
            document.getElementById('proficiency_error').textContent = 'Proficiency is required';
            valid = false;
        }
        else{
            document.getElementById('proficiency_error').textContent = '';
        }

        console.log(valid,"valid");
        if(!valid){
            event.preventDefault();
        }
    })


})