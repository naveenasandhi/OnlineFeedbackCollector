document.addEventListener("DOMContentLoaded", () => {

    const form = document.querySelector("form");

    form.addEventListener("submit", function(e){

        const rating =
            document.querySelector("[name='rating']").value;

        if(rating === ""){
            alert("Please select rating");
            e.preventDefault();
        }

    });

});