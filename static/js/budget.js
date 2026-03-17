$$(document).ready(function(){

    $("#budgetForm").submit(function(e){
        e.preventDefault();

        $.ajax({
            url: "/budget/create/",
            type: "POST",
            data: $(this).serialize(),

            success: function(response){

                if(response.status === "success"){

                    $("#budgetTable").append(
                        "<tr><td>"+response.category+"</td><td>"+response.amount+"</td></tr>"
                    );

                    $("#budgetForm")[0].reset();
                }

            }

        });

    });

});