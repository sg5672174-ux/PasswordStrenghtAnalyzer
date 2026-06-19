const passwordInput = document.getElementById("password");

passwordInput.addEventListener("input", async () => {

    const password = passwordInput.value;

    const response = await fetch("/check",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            password:password
        })
    });

    const data = await response.json();

    document.getElementById("strength").innerText =
        "Strength: " + data.strength;

    document.getElementById("score").innerText =
        "Score: " + data.score + "/100";

    const bar = document.getElementById("strength-bar");

    bar.style.width = data.score + "%";

    if(data.score < 30)
        bar.style.background = "red";
    else if(data.score < 50)
        bar.style.background = "orange";
    else if(data.score < 70)
        bar.style.background = "yellow";
    else if(data.score < 90)
        bar.style.background = "lightgreen";
    else
        bar.style.background = "green";

    const feedback = document.getElementById("feedback");

    feedback.innerHTML = "";

    data.suggestions.forEach(item => {
        feedback.innerHTML += `<p>• ${item}</p>`;
    });

});

function togglePassword(){

    const input = document.getElementById("password");

    if(input.type === "password")
        input.type = "text";
    else
        input.type = "password";
}