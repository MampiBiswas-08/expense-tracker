$(document).ready(function(){

    $.ajax({

        url: "/dashboard/data/",
        type: "GET",

        success: function(response){

            $("#totalBudget").text(response.total_budget);
            $("#totalExpense").text(response.total_expense);
            $("#balance").text(response.balance);

        }

    });

});