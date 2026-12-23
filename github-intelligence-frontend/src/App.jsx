import { BrowserRouter, Routes, Route, Link } from "react-router-dom";
import Login from "./pages/Login";
import Signup from "./pages/Signup";
import Analyzer from "./pages/Analyzer";

function Home() {
  return (
    <div className="min-h-screen bg-[#fafafa] text-[#171717]">

      {/* Header */}
      <header className="border-b border-gray-200 bg-white">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-6 py-5">

          <Link to="/" className="text-xl font-semibold tracking-tight">
            GitScope
            <span className="text-gray-400"> AI</span>
          </Link>

          <div className="flex items-center gap-6 text-sm text-gray-500">

            <button className="transition hover:text-black">
              Features
            </button>

            <button className="transition hover:text-black">
              How it works
            </button>

            <Link
              to="/login"
              className="rounded-lg border border-gray-300 px-4 py-2 text-gray-800 transition hover:bg-gray-100"
            >
              Login
            </Link>

          </div>

        </div>
      </header>

      {/* Main */}
      <main className="mx-auto max-w-6xl px-6">

        <section className="flex min-h-[calc(100vh-80px)] flex-col items-center justify-center py-20">

          <div className="max-w-3xl text-center">

            <p className="mb-5 text-sm font-medium uppercase tracking-[0.2em] text-gray-500">
              GitHub Intelligence
            </p>

            <h1 className="text-5xl font-semibold leading-tight tracking-tight sm:text-6xl">
              Turn your GitHub into
              <br />
              <span className="text-gray-400">
                career insight.
              </span>
            </h1>

            <p className="mx-auto mt-6 max-w-2xl text-lg leading-8 text-gray-500">
              Analyze your repositories, discover your technical skills,
              identify skill gaps, and understand what to learn next.
            </p>

          </div>

          {/* Analyzer Card */}
          <div className="mt-12 w-full max-w-2xl rounded-2xl border border-gray-200 bg-white p-8 shadow-sm">

            <div>
              <label className="mb-2 block text-sm font-medium text-gray-800">
                GitHub Username
              </label>

              <input
                type="text"
                placeholder="Enter your GitHub username"
                className="w-full rounded-lg border border-gray-300 bg-white px-4 py-3 text-sm outline-none transition placeholder:text-gray-400 focus:border-gray-700"
              />
            </div>

            <div className="mt-6">

              <label className="mb-2 block text-sm font-medium text-gray-800">
                Target Career
              </label>

              <select
                className="w-full rounded-lg border border-gray-300 bg-white px-4 py-3 text-sm outline-none transition focus:border-gray-700"
                defaultValue="software_engineer"
              >
                <option value="software_engineer">
                  Software Engineer
                </option>

                <option value="ai_ml_engineer">
                  AI / ML Engineer
                </option>

                <option value="data_scientist">
                  Data Scientist
                </option>

                <option value="data_analyst">
                  Data Analyst
                </option>

                <option value="ui_ux_designer">
                  UI / UX Designer
                </option>
              </select>

            </div>

            <button
              className="mt-8 w-full rounded-lg bg-[#171717] px-5 py-3.5 text-sm font-medium text-white transition hover:bg-gray-800"
            >
              Analyze GitHub →
            </button>

          </div>

          <div className="mt-10 flex flex-wrap justify-center gap-x-8 gap-y-3 text-sm text-gray-400">
            <span>Repositories</span>
            <span>•</span>
            <span>Technical Skills</span>
            <span>•</span>
            <span>Project Evidence</span>
            <span>•</span>
            <span>Skill Gaps</span>
          </div>

        </section>

      </main>

    </div>
  );
}

function App() {
  return (
    <BrowserRouter>
      <Routes>

        <Route path="/" element={<Home />} />

        <Route path="/login" element={<Login />} />

        <Route path="/signup" element={<Signup />} />
        <Route path="/analyzer" element={<Analyzer />} />

      </Routes>
    </BrowserRouter>
  );
}

export default App;