import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";

function Login() {
  const navigate = useNavigate();

  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");

  const handleLogin = () => {
    setError("");

    // Check empty fields
    if (!email.trim() || !password.trim()) {
      setError("Please enter your email and password.");
      return;
    }

    // Get registered user
    const storedUser = localStorage.getItem("gitscope_user");

    if (!storedUser) {
      setError("No account found. Please create an account first.");
      return;
    }

    const user = JSON.parse(storedUser);

    // Check credentials
    if (
      email.trim().toLowerCase() !== user.email.toLowerCase() ||
      password !== user.password
    ) {
      setError("Invalid email or password.");
      return;
    }

    // Login successful
    localStorage.setItem("gitscope_logged_in", "true");

    // Save currently logged-in user
    localStorage.setItem(
      "gitscope_current_user",
      JSON.stringify({
        name: user.name,
        email: user.email,
      })
    );

    // Go to analyzer
    navigate("/analyzer");
  };

  return (
    <div className="min-h-screen bg-[#fafafa] text-[#171717]">

      {/* Header */}
      <header className="border-b border-gray-200 bg-white">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-6 py-5">

          <Link
            to="/"
            className="text-xl font-semibold tracking-tight"
          >
            GitScope
            <span className="text-gray-400"> AI</span>
          </Link>

          <Link
            to="/"
            className="text-sm text-gray-500 transition hover:text-black"
          >
            Back to Home
          </Link>

        </div>
      </header>

      {/* Login */}
      <main className="flex min-h-[calc(100vh-73px)] items-center justify-center px-6">

        <div className="w-full max-w-md">

          {/* Heading */}
          <div className="text-center">

            <p className="text-sm font-medium uppercase tracking-[0.2em] text-gray-500">
              Welcome back
            </p>

            <h1 className="mt-3 text-3xl font-semibold tracking-tight">
              Sign in to GitScope
            </h1>

            <p className="mt-3 text-sm leading-6 text-gray-500">
              Continue your GitHub intelligence journey.
            </p>

          </div>

          {/* Login Card */}
          <div className="mt-8 rounded-2xl border border-gray-200 bg-white p-8 shadow-sm">

            {/* Email */}
            <div>

              <label className="mb-2 block text-sm font-medium">
                Email
              </label>

              <input
                type="email"
                value={email}
                onChange={(e) => {
                  setEmail(e.target.value);
                  setError("");
                }}
                onKeyDown={(e) => {
                  if (e.key === "Enter") {
                    handleLogin();
                  }
                }}
                placeholder="you@example.com"
                className="w-full rounded-lg border border-gray-300 px-4 py-3 text-sm outline-none transition focus:border-gray-700"
              />

            </div>

            {/* Password */}
            <div className="mt-5">

              <div className="mb-2 flex items-center justify-between">

                <label className="text-sm font-medium">
                  Password
                </label>

                <button
                  type="button"
                  className="text-xs text-gray-500 hover:text-black"
                  onClick={() =>
                    setError("Password reset is not available yet.")
                  }
                >
                  Forgot password?
                </button>

              </div>

              <input
                type="password"
                value={password}
                onChange={(e) => {
                  setPassword(e.target.value);
                  setError("");
                }}
                onKeyDown={(e) => {
                  if (e.key === "Enter") {
                    handleLogin();
                  }
                }}
                placeholder="Enter your password"
                className="w-full rounded-lg border border-gray-300 px-4 py-3 text-sm outline-none transition focus:border-gray-700"
              />

            </div>

            {/* Error */}
            {error && (
              <div className="mt-5 rounded-lg border border-red-200 bg-red-50 px-4 py-3">

                <p className="text-sm font-medium text-red-700">
                  Sign in failed
                </p>

                <p className="mt-1 text-sm text-red-600">
                  {error}
                </p>

              </div>
            )}

            {/* Sign In */}
            <button
              type="button"
              onClick={handleLogin}
              className="mt-7 w-full rounded-lg bg-[#171717] px-5 py-3.5 text-sm font-medium text-white transition hover:bg-gray-800"
            >
              Sign In
            </button>

            {/* Signup */}
            <p className="mt-6 text-center text-sm text-gray-500">

              Don't have an account?{" "}

              <Link
                to="/signup"
                className="font-medium text-[#171717] hover:underline"
              >
                Create one
              </Link>

            </p>

          </div>

        </div>

      </main>

    </div>
  );
}

export default Login;