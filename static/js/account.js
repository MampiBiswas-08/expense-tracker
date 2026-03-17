$(document).ready(function(){

    $("#loginForm").submit(function(e){
        e.preventDefault();

        $.ajax({
            url: "/accounts/login/",
            type: "POST",
            data: $(this).serialize(),
            success: function(response){

                if(response.status === "success"){
                    window.location.href = "/dashboard/";
                }
                else{
                    $("#error").text(response.message);
                }

            }
        });

    });

});