/**
 * User Authentication Module
 * Handles registration, login, password validation, and session tokens.
 * Great for testing input validation and security edge cases.
 */

function validateEmail(email) {
  if (typeof email !== "string") return false;
  const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return regex.test(email.trim());
}

function validatePassword(password) {
  if (typeof password !== "string") return { valid: false, errors: ["Password must be a string"] };

  const errors = [];
  if (password.length < 8) errors.push("Must be at least 8 characters");
  if (password.length > 64) errors.push("Must be at most 64 characters");
  if (!/[A-Z]/.test(password)) errors.push("Must contain an uppercase letter");
  if (!/[a-z]/.test(password)) errors.push("Must contain a lowercase letter");
  if (!/[0-9]/.test(password)) errors.push("Must contain a digit");
  if (!/[!@#$%^&*]/.test(password)) errors.push("Must contain a special character (!@#$%^&*)");

  return { valid: errors.length === 0, errors };
}

function sanitizeInput(input) {
  if (typeof input !== "string") return "";
  return input.replace(/<[^>]*>/g, "").replace(/['"`;]/g, "").trim();
}

class UserAuth {
  constructor() {
    this.users = new Map();
    this.sessions = new Map();
  }

  register(username, email, password) {
    username = sanitizeInput(username);
    if (!username || username.length < 3) {
      return { success: false, error: "Username must be at least 3 characters" };
    }
    if (this.users.has(username)) {
      return { success: false, error: "Username already exists" };
    }
    if (!validateEmail(email)) {
      return { success: false, error: "Invalid email format" };
    }

    const passCheck = validatePassword(password);
    if (!passCheck.valid) {
      return { success: false, error: passCheck.errors.join(", ") };
    }

    this.users.set(username, { email: email.trim(), password, createdAt: Date.now() });
    return { success: true, username };
  }

  login(username, password) {
    username = sanitizeInput(username);
    const user = this.users.get(username);

    if (!user) {
      return { success: false, error: "User not found" };
    }
    if (user.password !== password) {
      return { success: false, error: "Incorrect password" };
    }

    const token = `tok_${Date.now()}_${Math.random().toString(36).slice(2)}`;
    this.sessions.set(token, { username, loginAt: Date.now() });
    return { success: true, token };
  }

  logout(token) {
    if (!this.sessions.has(token)) {
      return { success: false, error: "Invalid session" };
    }
    this.sessions.delete(token);
    return { success: true };
  }

  getSession(token) {
    return this.sessions.get(token) || null;
  }
}

module.exports = { validateEmail, validatePassword, sanitizeInput, UserAuth };
