import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";

const API_URL = "http://127.0.0.1:5000/api/analyze";

function Analyzer() {
  const navigate = useNavigate();

  // =========================
  // STATE
  // =========================

  const [username, setUsername] = useState(() => {
    return localStorage.getItem("gitscope_github_username") || "";
  });

  const [targetRole, setTargetRole] = useState(() => {
    return localStorage.getItem("gitscope_target_role") || "software_engineer";
  });

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState(null);

  // =========================
  // PROTECT ANALYZER
  // =========================

  useEffect(() => {
    const loggedIn = localStorage.getItem("gitscope_logged_in");

    if (loggedIn !== "true") {
      navigate("/login", { replace: true });
    }
  }, [navigate]);

  // =========================
  // FORMAT ROLE
  // =========================

  const formatRole = (role) => {
    if (!role) return "Not specified";

    return role
      .replaceAll("_", " ")
      .replace(/\b\w/g, (letter) => letter.toUpperCase());
  };

  // =========================
  // ANALYZE GITHUB
  // =========================

  const analyzeGitHub = async () => {
    const cleanUsername = username.trim();

    console.log("=================================");
    console.log("GitScope Analysis Started");
    console.log("Username:", cleanUsername);
    console.log("Target Role:", targetRole);
    console.log("=================================");

    // Validate username
    if (!cleanUsername) {
      setError("Please enter your GitHub username.");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    try {
      console.log("Connecting to Flask backend...");
      console.log("API:", API_URL);

      const response = await fetch(API_URL, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          username: cleanUsername,
          target_role: targetRole,
        }),
      });

      console.log("Backend status:", response.status);

      // Try to read JSON response
      let data;

      try {
        data = await response.json();
      } catch {
        throw new Error(
          "The backend returned an invalid response."
        );
      }

      console.log("Backend response:", data);

      // Backend error
      if (!response.ok) {
        throw new Error(
          data?.error ||
            `Analysis failed with status ${response.status}.`
        );
      }

      // Application-level error
      if (!data?.success) {
        throw new Error(
          data?.error || "GitHub analysis was not successful."
        );
      }

      // Save username and role
      localStorage.setItem(
        "gitscope_github_username",
        cleanUsername
      );

      localStorage.setItem(
        "gitscope_target_role",
        targetRole
      );

      // Save result
      setResult(data);

      console.log("=================================");
      console.log("GitScope Analysis Completed");
      console.log("=================================");

    } catch (err) {
      console.error("GitScope Analysis Error:", err);

      if (err instanceof TypeError) {
        setError(
          "Unable to connect to the GitScope backend. Please make sure Flask is running on port 5000."
        );
      } else {
        setError(
          err?.message ||
            "Something went wrong while analyzing the GitHub profile."
        );
      }
    } finally {
      setLoading(false);
    }
  };

  // =========================
  // LOGOUT
  // =========================

  const handleLogout = () => {
    localStorage.removeItem("gitscope_logged_in");

    setResult(null);

    navigate("/login", { replace: true });
  };

  // =========================
  // ENTER KEY
  // =========================

  const handleUsernameKeyDown = (event) => {
    if (event.key === "Enter" && !loading) {
      analyzeGitHub();
    }
  };

  return (
    <div className="min-h-screen bg-[#fafafa] text-[#171717]">

      {/* =====================================================
          HEADER
      ===================================================== */}

      <header className="border-b border-gray-200 bg-white">

        <div className="mx-auto flex max-w-6xl items-center justify-between px-6 py-5">

          {/* Logo */}

          <div className="text-xl font-semibold tracking-tight">
            GitScope
            <span className="text-gray-400"> AI</span>
          </div>

          {/* Navigation */}

          <div className="flex items-center gap-6 text-sm text-gray-500">

            <button
              type="button"
              className="transition hover:text-black"
            >
              Dashboard
            </button>

            <button
              type="button"
              className="transition hover:text-black"
            >
              History
            </button>

            <button
              type="button"
              className="transition hover:text-black"
            >
              Profile
            </button>

            <button
              type="button"
              onClick={handleLogout}
              className="rounded-lg border border-gray-300 px-4 py-2 text-gray-800 transition hover:bg-gray-100"
            >
              Logout
            </button>

          </div>

        </div>

      </header>


      {/* =====================================================
          MAIN
      ===================================================== */}

      <main className="mx-auto max-w-6xl px-6 py-16">

        {/* =================================================
            PAGE HEADING
        ================================================= */}

        <div className="max-w-3xl">

          <p className="text-sm font-medium uppercase tracking-[0.2em] text-gray-500">
            GitHub Intelligence
          </p>

          <h1 className="mt-4 text-4xl font-semibold tracking-tight sm:text-5xl">
            Analyze your GitHub profile.
          </h1>

          <p className="mt-5 max-w-2xl text-lg leading-8 text-gray-500">
            Discover your technical strengths, identify skill gaps,
            and get personalized learning recommendations based on
            your target career.
          </p>

        </div>


        {/* =================================================
            ANALYZER CARD
        ================================================= */}

        <div className="mt-12 max-w-3xl rounded-2xl border border-gray-200 bg-white p-8 shadow-sm">

          {/* ================= USERNAME ================= */}

          <div>

            <label className="mb-2 block text-sm font-medium">
              GitHub Username
            </label>

            <input
              type="text"
              value={username}
              onChange={(event) => {
                setUsername(event.target.value);
                setError("");
              }}
              onKeyDown={handleUsernameKeyDown}
              placeholder="e.g. torvalds"
              disabled={loading}
              autoComplete="off"
              className="w-full rounded-lg border border-gray-300 px-4 py-3 text-sm outline-none transition placeholder:text-gray-400 focus:border-gray-700 disabled:cursor-not-allowed disabled:bg-gray-100"
            />

            <p className="mt-2 text-xs text-gray-400">
              Enter your public GitHub username.
            </p>

          </div>


          {/* ================= TARGET CAREER ================= */}

          <div className="mt-7">

            <label className="mb-2 block text-sm font-medium">
              Target Career
            </label>

            <select
              value={targetRole}
              onChange={(event) => {
                setTargetRole(event.target.value);
                setError("");
              }}
              disabled={loading}
              className="w-full rounded-lg border border-gray-300 bg-white px-4 py-3 text-sm outline-none transition focus:border-gray-700 disabled:cursor-not-allowed disabled:bg-gray-100"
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


          {/* ================= ERROR ================= */}

          {error && (

            <div className="mt-5 rounded-lg border border-red-200 bg-red-50 px-4 py-3">

              <p className="text-sm font-medium text-red-700">
                Analysis failed
              </p>

              <p className="mt-1 text-sm leading-6 text-red-600">
                {error}
              </p>

            </div>

          )}


          {/* ================= ANALYZE BUTTON ================= */}

          <button
            type="button"
            onClick={analyzeGitHub}
            disabled={loading}
            className="mt-8 w-full rounded-lg bg-[#171717] px-5 py-3.5 text-sm font-medium text-white transition hover:bg-gray-800 disabled:cursor-not-allowed disabled:opacity-60"
          >

            {loading ? (

              <span className="flex items-center justify-center gap-2">

                <span className="h-4 w-4 animate-spin rounded-full border-2 border-white border-t-transparent" />

                Analyzing GitHub...

              </span>

            ) : (

              "Analyze GitHub →"

            )}

          </button>


          {/* ================= LOADING MESSAGE ================= */}

          {loading && (

            <div className="mt-4 text-center">

              <p className="text-xs leading-5 text-gray-400">
                GitScope is analyzing repositories, technical
                skills, evidence, and career gaps.
              </p>

              <p className="mt-1 text-xs text-gray-400">
                This may take a few seconds.
              </p>

            </div>

          )}

        </div>


        {/* =================================================
            RESULTS
        ================================================= */}

        {result && (

          <section className="mt-14 max-w-5xl">

            {/* ================= RESULT HEADER ================= */}

            <div className="flex flex-col gap-4 sm:flex-row sm:items-end sm:justify-between">

              <div>

                <p className="text-sm font-medium uppercase tracking-[0.2em] text-gray-500">
                  Analysis Results
                </p>

                <h2 className="mt-2 text-3xl font-semibold tracking-tight">
                  GitHub career profile
                </h2>

                <p className="mt-2 text-sm text-gray-500">
                  Analysis for @{result.username}
                </p>

              </div>

              <a
                href={`https://github.com/${result.username}`}
                target="_blank"
                rel="noreferrer"
                className="text-sm font-medium text-gray-600 hover:text-black hover:underline"
              >
                View GitHub →
              </a>

            </div>


            {/* =================================================
                SUMMARY CARDS
            ================================================= */}

            <div className="mt-8 grid gap-4 sm:grid-cols-3">

              {/* Overall Score */}

              <div className="rounded-xl border border-gray-200 bg-white p-6">

                <p className="text-sm text-gray-500">
                  Overall Score
                </p>

                <p className="mt-2 text-4xl font-semibold">
                  {result.score_report?.overall_score ?? 0}
                </p>

                <div className="mt-4 h-2 w-full overflow-hidden rounded-full bg-gray-200">

                  <div
                    className="h-full rounded-full bg-[#171717] transition-all duration-700"
                    style={{
                      width: `${Math.min(
                        Math.max(
                          result.score_report?.overall_score ?? 0,
                          0
                        ),
                        100
                      )}%`,
                    }}
                  />

                </div>

                <p className="mt-2 text-xs text-gray-400">
                  out of 100
                </p>

              </div>


              {/* Skill Coverage */}

              <div className="rounded-xl border border-gray-200 bg-white p-6">

                <p className="text-sm text-gray-500">
                  Skill Coverage
                </p>

                <p className="mt-2 text-4xl font-semibold">
                  {result.gap_report?.skill_coverage ?? 0}%
                </p>

                <div className="mt-4 h-2 w-full overflow-hidden rounded-full bg-gray-200">

                  <div
                    className="h-full rounded-full bg-[#171717] transition-all duration-700"
                    style={{
                      width: `${Math.min(
                        Math.max(
                          result.gap_report?.skill_coverage ?? 0,
                          0
                        ),
                        100
                      )}%`,
                    }}
                  />

                </div>

                <p className="mt-2 text-xs text-gray-400">
                  {result.gap_report?.detected_skills ?? 0} skills detected
                </p>

              </div>


              {/* Target Career */}

              <div className="rounded-xl border border-gray-200 bg-white p-6">

                <p className="text-sm text-gray-500">
                  Target Career
                </p>

                <p className="mt-3 text-lg font-semibold">
                  {formatRole(result.target_role)}
                </p>

                <p className="mt-2 text-xs text-gray-400">
                  Based on GitHub evidence
                </p>

              </div>

            </div>


            {/* =================================================
                SKILLS
            ================================================= */}

            <div className="mt-8 grid gap-6 md:grid-cols-3">

              {/* Strong Skills */}

              <div className="rounded-xl border border-gray-200 bg-white p-6">

                <h3 className="font-semibold">
                  Strong Skills
                </h3>

                <p className="mt-1 text-xs text-gray-400">
                  Skills strongly demonstrated
                </p>

                <div className="mt-4 flex flex-wrap gap-2">

                  {result.gap_report?.strong_skills?.length > 0 ? (

                    result.gap_report.strong_skills.map(
                      (skill) => (

                        <span
                          key={skill}
                          className="rounded-full bg-gray-100 px-3 py-1.5 text-sm"
                        >
                          {skill}
                        </span>

                      )
                    )

                  ) : (

                    <span className="text-sm text-gray-400">
                      No strong skills detected
                    </span>

                  )}

                </div>

              </div>


              {/* Moderate Skills */}

              <div className="rounded-xl border border-gray-200 bg-white p-6">

                <h3 className="font-semibold">
                  Moderate Skills
                </h3>

                <p className="mt-1 text-xs text-gray-400">
                  Skills with developing evidence
                </p>

                <div className="mt-4 flex flex-wrap gap-2">

                  {result.gap_report?.moderate_skills?.length > 0 ? (

                    result.gap_report.moderate_skills.map(
                      (skill) => (

                        <span
                          key={skill}
                          className="rounded-full border border-gray-300 px-3 py-1.5 text-sm"
                        >
                          {skill}
                        </span>

                      )
                    )

                  ) : (

                    <span className="text-sm text-gray-400">
                      No moderate skills detected
                    </span>

                  )}

                </div>

              </div>


              {/* Missing Skills */}

              <div className="rounded-xl border border-gray-200 bg-white p-6">

                <h3 className="font-semibold">
                  Skills to Develop
                </h3>

                <p className="mt-1 text-xs text-gray-400">
                  Skills recommended for your role
                </p>

                <div className="mt-4 flex flex-wrap gap-2">

                  {result.gap_report?.missing_skills?.length > 0 ? (

                    result.gap_report.missing_skills.map(
                      (skill) => (

                        <span
                          key={skill}
                          className="rounded-full bg-gray-50 px-3 py-1.5 text-sm text-gray-600"
                        >
                          {skill}
                        </span>

                      )
                    )

                  ) : (

                    <span className="text-sm text-gray-400">
                      No missing skills detected
                    </span>

                  )}

                </div>

              </div>

            </div>


            {/* =================================================
                LEARNING RECOMMENDATIONS
            ================================================= */}

            <div className="mt-8 rounded-xl border border-gray-200 bg-white p-6">

              <p className="text-sm text-gray-500">
                Personalized Learning
              </p>

              <h3 className="mt-1 text-xl font-semibold">
                Recommended next steps
              </h3>

              <p className="mt-2 text-sm leading-6 text-gray-500">
                Recommendations are based on the skills that need
                strengthening for your selected career.
              </p>


              <div className="mt-6 divide-y divide-gray-200">

                {result.learning_report?.recommendations?.length > 0 ? (

                  result.learning_report.recommendations.map(
                    (recommendation, index) => (

                      <div
                        key={`${recommendation.skill}-${index}`}
                        className="py-5 first:pt-0 last:pb-0"
                      >

                        <div className="flex items-start justify-between gap-4">

                          <div>

                            <p className="text-xs uppercase tracking-wider text-gray-400">
                              Recommendation {index + 1}
                            </p>

                            <h4 className="mt-1 font-semibold">
                              {recommendation.skill}
                            </h4>

                          </div>

                          <span className="text-sm text-gray-400">
                            {recommendation.topics?.length ?? 0} topics
                          </span>

                        </div>


                        {/* Topics */}

                        {recommendation.topics?.length > 0 && (

                          <div className="mt-3 flex flex-wrap gap-2">

                            {recommendation.topics.map(
                              (topic, topicIndex) => (

                                <span
                                  key={`${topic}-${topicIndex}`}
                                  className="rounded-md border border-gray-200 px-2.5 py-1 text-xs text-gray-600"
                                >
                                  {topic}
                                </span>

                              )
                            )}

                          </div>

                        )}


                        {/* Project */}

                        {recommendation.project && (

                          <p className="mt-3 text-sm text-gray-500">

                            Suggested project:{" "}

                            <span className="font-medium text-gray-700">
                              {recommendation.project}
                            </span>

                          </p>

                        )}

                      </div>

                    )
                  )

                ) : (

                  <p className="py-5 text-sm text-gray-500">
                    No learning recommendations available.
                  </p>

                )}

              </div>

            </div>


            {/* =================================================
                ANALYZE ANOTHER PROFILE
            ================================================= */}

            <div className="mt-8 flex flex-col gap-3 sm:flex-row">

              <button
                type="button"
                onClick={() => {
                  setResult(null);
                  setError("");
                  window.scrollTo({
                    top: 0,
                    behavior: "smooth",
                  });
                }}
                className="rounded-lg bg-[#171717] px-5 py-3 text-sm font-medium text-white transition hover:bg-gray-800"
              >
                Analyze Again
              </button>

              <a
                href={`https://github.com/${result.username}`}
                target="_blank"
                rel="noreferrer"
                className="rounded-lg border border-gray-300 px-5 py-3 text-center text-sm font-medium text-gray-800 transition hover:bg-gray-100"
              >
                Open GitHub Profile
              </a>

            </div>

          </section>

        )}


        {/* =================================================
            WHAT GITSCOPE ANALYZES
        ================================================= */}

        {!result && (

          <section className="mt-16">

            <h2 className="text-xl font-semibold">
              What GitScope analyzes
            </h2>

            <p className="mt-2 text-sm text-gray-500">
              Your GitHub activity is evaluated against the career
              you select above.
            </p>


            <div className="mt-6 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">

              {/* Repositories */}

              <div className="rounded-xl border border-gray-200 bg-white p-5">

                <h3 className="font-medium">
                  Repositories
                </h3>

                <p className="mt-2 text-sm leading-6 text-gray-500">
                  Understand your projects and development activity.
                </p>

              </div>


              {/* Technical Skills */}

              <div className="rounded-xl border border-gray-200 bg-white p-5">

                <h3 className="font-medium">
                  Technical Skills
                </h3>

                <p className="mt-2 text-sm leading-6 text-gray-500">
                  Identify skills demonstrated through your projects.
                </p>

              </div>


              {/* Skill Evidence */}

              <div className="rounded-xl border border-gray-200 bg-white p-5">

                <h3 className="font-medium">
                  Skill Evidence
                </h3>

                <p className="mt-2 text-sm leading-6 text-gray-500">
                  Connect your repositories with real technical evidence.
                </p>

              </div>


              {/* Skill Gaps */}

              <div className="rounded-xl border border-gray-200 bg-white p-5">

                <h3 className="font-medium">
                  Skill Gaps
                </h3>

                <p className="mt-2 text-sm leading-6 text-gray-500">
                  Find the skills you need to strengthen for your
                  target role.
                </p>

              </div>

            </div>

          </section>

        )}

      </main>

    </div>
  );
}

export default Analyzer;