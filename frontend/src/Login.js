import React, { useState } from "react";

function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const handleLogin = async (e) => {
    e.preventDefault();

    try {
      const response = await fetch("http://localhost:5000/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password }),
      });

      const data = await response.json();

      if (response.ok) {
        alert("✅ Login successful! Redirecting to Streamnet...");
        window.location.href = "http://localhost:3001"; // redirect to Streamnet app
      } else {
        alert("❌ " + data.message);
      }
    } catch (error) {
      alert("⚠️ Server not reachable: " + error.message);
    }
  };

  return (
    <div style={styles.container}>
      {/* 👇 Change this heading text */}
      <h1 style={styles.title}>🚀 Welcome to ZenHealth</h1>

      <form onSubmit={handleLogin} style={styles.form}>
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
          Login
        </button>
      </form>

      <p>
        Don’t have an account?{" "}
        <a href="/register" style={{ color: "#e50914" }}>Create one</a>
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

export default Login;
