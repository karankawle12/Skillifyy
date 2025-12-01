import { useState } from "react";
import { useNavigate } from "react-router-dom";
import MainLayout from "@/components/layout/MainLayout";
import Reveal from "@/components/ui/reveal";
import { ArrowRight, CheckCircle2 } from "lucide-react";

type Domain = "machine-learning" | "web-development";

export default function SkillAnalyzer() {
  const [selectedDomain, setSelectedDomain] = useState<Domain | null>(null);
  const [programmingExp, setProgrammingExp] = useState("");
  const [pastExperience, setPastExperience] = useState("");
  const [learningGoal, setLearningGoal] = useState("");
  const [step, setStep] = useState<"domain" | "form">("domain");

  const navigate = useNavigate();

  const domains = [
    {
      id: "machine-learning" as Domain,
      title: "Machine Learning",
      description: "Learn AI, Python, algorithms, and ML basics",
      icon: "🤖",
    },
    {
      id: "web-development" as Domain,
      title: "Web Development",
      description: "Master HTML, CSS, JavaScript, and frameworks",
      icon: "🌐",
    },
  ];

  const handleSelectDomain = (domain: Domain) => {
    setSelectedDomain(domain);
    setStep("form");
  };

  const handleStartQuiz = () => {
    if (!selectedDomain || !programmingExp || !pastExperience || !learningGoal) {
      alert("Please fill in all fields.");
      return;
    }

    // Save EXACT KEYS required by backend
    localStorage.setItem("selected_domain", selectedDomain);
    localStorage.setItem("programming_exp", programmingExp); // exp
    localStorage.setItem("past_experience", pastExperience); // past
    localStorage.setItem("learning_goal", learningGoal);

    navigate("/quiz");
  };

  const handleBack = () => {
    setStep("domain");
    setSelectedDomain(null);
  };

  return (
    <MainLayout>
      <div className="flex-1 space-y-8 p-6 lg:p-8">
        <Reveal className="space-y-2" delay={0}>
          <h1 className="text-4xl font-bold text-white">Skill Analyzer</h1>
          <p className="text-muted-foreground">
            {step === "domain" ? "Select a domain to begin" : "Tell us about your background"}
          </p>
        </Reveal>

        {/* ------------------ STEP 1: DOMAIN ------------------ */}
        {step === "domain" ? (
          <div className="grid gap-6 md:grid-cols-2 max-w-4xl">
            {domains.map((domain, index) => (
              <Reveal
                key={domain.id}
                className={`group relative cursor-pointer overflow-hidden rounded-2xl border-2 p-8 backdrop-blur-sm transition duration-300 ${
                  selectedDomain === domain.id
                    ? "border-cyan-400 bg-cyan-500/20"
                    : "border-white/10 bg-gradient-to-br from-white/10 to-white/5 hover:border-cyan-400/50 hover:bg-white/15 hover:-translate-y-1"
                }`}
                onClick={() => handleSelectDomain(domain.id)}
                delay={100 + index * 100}
              >
                <div className="flex items-start justify-between mb-4">
                  <span className="text-5xl">{domain.icon}</span>
                  {selectedDomain === domain.id && (
                    <CheckCircle2 className="h-6 w-6 text-cyan-400" />
                  )}
                </div>

                <h3 className="text-2xl font-bold text-white mb-2">{domain.title}</h3>
                <p className="text-muted-foreground mb-6">
                  {domain.description}
                </p>

                <button
                  onClick={(e) => {
                    e.stopPropagation();
                    handleSelectDomain(domain.id);
                  }}
                  className="mt-4 flex items-center gap-2 font-semibold text-cyan-400 transition group-hover:text-cyan-300"
                >
                  Select <ArrowRight className="h-4 w-4" />
                </button>
              </Reveal>
            ))}
          </div>
        ) : (
          /* ------------------ STEP 2: BACKGROUND FORM ------------------ */
          <div className="max-w-2xl">
            <div className="rounded-2xl border border-white/10 bg-gradient-to-br from-white/10 to-white/5 p-8 backdrop-blur-sm">
              <form className="space-y-6">

                {/* Programming Experience */}
                <div>
                  <label className="block text-sm font-semibold text-foreground mb-3">
                    Programming Experience
                  </label>
                  <select
                    value={programmingExp}
                    onChange={(e) => setProgrammingExp(e.target.value)}
                    className="w-full rounded-lg border border-white/10 bg-black/20 px-4 py-3 text-white"
                  >
                    <option value="">Select experience level</option>
                    <option value="beginner">Beginner (0–1 yrs)</option>
                    <option value="intermediate">Intermediate (1–3 yrs)</option>
                    <option value="advanced">Advanced (3+ yrs)</option>
                  </select>
                </div>

                {/* Past Experience */}
                <div>
                  <label className="block text-sm font-semibold text-foreground mb-3">
                    Past Experience in {selectedDomain === "machine-learning" ? "AI/ML" : "Web Development"}
                  </label>
                  <select
                    value={pastExperience}
                    onChange={(e) => setPastExperience(e.target.value)}
                    className="w-full rounded-lg border border-white/10 bg-black/20 px-4 py-3 text-white"
                  >
                    <option value="">Select past experience</option>
                    <option value="none">No prior experience</option>
                    <option value="some">Some theoretical knowledge</option>
                    <option value="practical">Practical experience</option>
                  </select>
                </div>

                {/* Learning Goal */}
                <div>
                  <label className="block text-sm font-semibold text-foreground mb-3">
                    What’s your learning goal?
                  </label>
                  <textarea
                    rows={4}
                    value={learningGoal}
                    onChange={(e) => setLearningGoal(e.target.value)}
                    placeholder="e.g., Build AI apps, get a dev job, etc."
                    className="w-full rounded-lg border border-white/10 bg-black/20 px-4 py-3 text-white"
                  />
                </div>

                {/* Buttons */}
                <div className="flex gap-4 pt-4">
                  <button
                    type="button"
                    onClick={handleBack}
                    className="flex-1 rounded-lg border border-white/10 bg-white/5 px-6 py-3 text-white"
                  >
                    Back
                  </button>

                  <button
                    type="button"
                    onClick={handleStartQuiz}
                    className="btn-glow flex-1 flex items-center justify-center gap-2 px-6 py-3 text-base font-semibold uppercase tracking-[0.3em]"
                  >
                    Start Quiz <ArrowRight className="h-4 w-4" />
                  </button>
                </div>

              </form>
            </div>
          </div>
        )}
      </div>
    </MainLayout>
  );
}
