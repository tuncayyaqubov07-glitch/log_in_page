function login() {
    let username = document.getElementById("username").value;
    let password = document.getElementById("password").value;

    fetch("http://127.0.0.1:5000/login", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            username: username,
            password: password
        })
    })
    .then(res => res.json())
    .then(data => {
        // ✅ Buraya əlavə etmisən
        if (data.message === "Login successful") {
            window.location.href = "success.html"; // düzgün olarsa success.html açılır
        } else {
            document.getElementById("message").innerText = data.message; // səhvdirsə mesaj göstər
        }
    })
    .catch(error => {
        console.error("Error:", error);
    });
}