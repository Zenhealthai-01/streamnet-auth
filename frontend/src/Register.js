import React, { useState } from "react";

function Register() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const handleRegister = async (e) => {
    e.preventDefault();

    const response = await fetch("http://localhost:5000/register", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email, password }),
    });

    const data = await response.json();

    if (response.ok) {
      alert("✅ Account created successfully! Please login.");
      window.location.href = "/"; // Redirect back to login page
    } else {
      alert("❌ " + data.message);
    }
  };

  return (
    <div style={styles.container}>
      <h1 style={styles.title}>🆕 Create Streamnet Account</h1>
      <form onSubmit={handleRegister} style={styles.form}>
        <input
          type="email"
          placeholder="Enter email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          style={styles.input}
        />
        <input
          type="password"
          placeholder="Enter password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          style={styles.input}
        />
        <button type="submit" style={styles.button}>
          Create Account
        </button>
      </form>
      <p>
        Already have an account?{" "}
        <a href="/" style={{ color: "#e50914" }}>Login</a>
      </p>
    </div>
  );
}

const styles = {
  container: { textAlign: "center", marginTop: "80px" },
  title: { fontSize: "28px", color: "#e50914", fontWeight: "bold" },
  form: { display: "flex", flexDirection: "column", alignItems: "center", gap: "10px", marginTop: "20px" },
  input: { padding: "10px", width: "250px", borderRadius: "5px", border: "1px solid #ccc" },
  button: { padding: "10px 20px", background: "#e50914", color: "white", border: "none", borderRadius: "5px", cursor: "pointer" }
};

export default Register;
