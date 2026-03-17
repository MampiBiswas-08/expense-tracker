$(document).ready(function(){

    $("#expenseForm").submit(function(e){
        e.preventDefault();

        $.ajax({

            url: "/expense/create/",
            type: "POST",
            data: $(this).serialize(),

            success: function(response){

                if(response.status === "success"){

                    $("#expenseTable").append(
                        "<tr><td>"+response.note+"</td><td>"+response.amount+"</td></tr>"
                    );

                    $("#expenseForm")[0].reset();
                }

            }

        });

    });

});