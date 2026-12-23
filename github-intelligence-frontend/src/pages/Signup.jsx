import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";

function Signup() {
  const navigate = useNavigate();

  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [error, setError] = useState("");

  const handleSignup = () => {
    if (!name || !email || !password || !confirmPassword) {
      setError("Please fill in all fields.");
      return;
    }

    if (password !== confirmPassword) {
      setError("Passwords do not match.");
      return;
    }

    localStorage.setItem(
    "gitscope_user",
    JSON.stringify({
      name,
      email,
      password,
    })
  );
  localStorage.removeItem("isLoggedIn");
  navigate("/login");
  };

  return (
    <div className="min-h-screen bg-[#fafafa] text-[#171717]">

      <header className="border-b border-gray-200 bg-white">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-6 py-5">

          <div className="text-xl font-semibold">
            GitScope
            <span className="text-gray-400"> AI</span>
          </div>

          <Link
            to="/"
            className="text-sm text-gray-500 hover:text-black"
          >
            Back to Home
          </Link>

        </div>
      </header>

      <main className="flex min-h-[calc(100vh-73px)] items-center justify-center px-6 py-10">

        <div className="w-full max-w-md">

          <div className="text-center">

            <p className="text-sm uppercase tracking-[0.2em] text-gray-500">
              Get started
            </p>

            <h1 className="mt-3 text-3xl font-semibold">
              Create your account
            </h1>

            <p className="mt-3 text-sm text-gray-500">
              Start turning your GitHub activity into career insight.
            </p>

          </div>

          <div className="mt-8 rounded-2xl border border-gray-200 bg-white p-8 shadow-sm">

            <label className="text-sm font-medium">
              Full Name
            </label>

            <input
              value={name}
              onChange={(e) => setName(e.target.value)}
              placeholder="Enter your name"
              className="mt-2 w-full rounded-lg border border-gray-300 px-4 py-3 text-sm outline-none"
            />

            <label className="mt-5 block text-sm font-medium">
              Email
            </label>

            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="you@example.com"
              className="mt-2 w-full rounded-lg border border-gray-300 px-4 py-3 text-sm outline-none"
            />

            <label className="mt-5 block text-sm font-medium">
              Password
            </label>

            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="Create a password"
              className="mt-2 w-full rounded-lg border border-gray-300 px-4 py-3 text-sm outline-none"
            />

            <label className="mt-5 block text-sm font-medium">
              Confirm Password
            </label>

            <input
              type="password"
              value={confirmPassword}
              onChange={(e) => setConfirmPassword(e.target.value)}
              placeholder="Confirm your password"
              className="mt-2 w-full rounded-lg border border-gray-300 px-4 py-3 text-sm outline-none"
            />

            {error && (
              <div className="mt-4 rounded-lg bg-red-50 p-3 text-sm text-red-600">
                {error}
              </div>
            )}

            <button
              onClick={handleSignup}
              className="mt-7 w-full rounded-lg bg-[#171717] px-5 py-3.5 text-sm font-medium text-white hover:bg-gray-800"
            >
              Create Account
            </button>

            <p className="mt-6 text-center text-sm text-gray-500">
              Already have an account?{" "}
              <Link
                to="/login"
                className="font-medium text-black hover:underline"
              >
                Sign in
              </Link>
            </p>

          </div>

        </div>

      </main>
    </div>
  );
}

export default Signup;