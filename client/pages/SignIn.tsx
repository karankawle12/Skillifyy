import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";
import { Mail, Lock, ArrowRight, CheckCircle, Sparkles } from "lucide-react";
import SkillifyLogo from "@/components/ui/skillify-logo";

export default function SignIn() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const navigate = useNavigate();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");
    setIsLoading(true);

    try {
      if (!email || !password) {
        setError("Please fill in all fields");
        return;
      }

      if (!email.includes("@")) {
        setError("Please enter a valid email");
        return;
      }

      localStorage.setItem("auth_token", "mock_token_" + Date.now());
      localStorage.setItem("user_email", email);
      localStorage.setItem("user_name", email.split("@")[0]);

      navigate("/dashboard");
    } catch (err) {
      setError("An error occurred. Please try again.");
    } finally {
      setIsLoading(false);
    }
  };

  const features = [
    { icon: Sparkles, text: "AI-Powered Skill Assessment" },
    { icon: CheckCircle, text: "Personalized Learning Paths" },
    { icon: Sparkles, text: "Real-Time Progress Tracking" },
  ];

  return (
    <div className="relative flex min-h-screen bg-background">

      {/* Background Glow */}
      <div className="pointer-events-none fixed inset-0 -z-10 opacity-40 
        [background-image:radial-gradient(circle_at_top_left,rgba(0,255,255,0.12),transparent_45%),
        radial-gradient(circle_at_bottom_right,rgba(127,0,255,0.12),transparent_45%)]" />

      {/* Left Section */}
      <div className="hidden flex-1 flex-col items-start justify-between 
        bg-gradient-to-br from-purple-900/30 via-transparent to-cyan-900/20 p-12 lg:flex">

        <div className="flex items-center gap-3">
          <div className="inline-flex h-12 w-12 items-center justify-center 
            rounded-full border border-white/10 shadow-glow">
            <SkillifyLogo className="h-10 w-10" />
          </div>
          <span className="text-2xl font-bold uppercase tracking-wider text-white">
            Skillify
          </span>
        </div>

        <div className="max-w-sm space-y-8">
          <div className="space-y-4">
            <h2 className="text-4xl font-bold text-white leading-tight">
              Master Any Skill with AI
            </h2>
            <p className="text-lg text-muted-foreground">
              Get personalized learning paths tailored to your goals and progress at your pace.
            </p>
          </div>

          <div className="space-y-4">
            {features.map((feature) => {
              const Icon = feature.icon;
              return (
                <div key={feature.text} className="flex items-center gap-3">
                  <Icon className="h-6 w-6 text-cyan-400 flex-shrink-0" />
                  <span className="text-foreground">{feature.text}</span>
                </div>
              );
            })}
          </div>

          <div className="space-y-3 border-t border-white/10 pt-8">
            <div className="flex items-center gap-3">
              <div className="flex h-10 w-10 items-center justify-center 
                rounded-full bg-cyan-400/20 text-cyan-400">
                ✓
              </div>
              <div>
                <p className="text-sm font-semibold text-white">50K+ Active Learners</p>
                <p className="text-xs text-muted-foreground">Trust Skillify for growth</p>
              </div>
            </div>
          </div>
        </div>

        <p className="text-sm text-muted-foreground">
          © 2025 Skillify. All rights reserved.
        </p>
      </div>

      {/* Right Section — Form */}
      <div className="flex flex-1 items-center justify-center px-6 py-12 sm:px-12">
        <div className="w-full max-w-md">

          {/* Mobile Logo */}
          <div className="mb-8 flex items-center justify-center lg:hidden">
            <Link to="/" className="flex items-center gap-2 transition hover:opacity-80">
              <div className="inline-flex h-10 w-10 items-center justify-center 
                rounded-full border border-white/10 shadow-glow">
                <SkillifyLogo className="h-8 w-8" />
              </div>
              <span className="text-xl font-bold uppercase tracking-wide text-white">
                Skillify
              </span>
            </Link>
          </div>

          {/* Form Container (FIXED: removed fade-in-element) */}
          <div className="rounded-2xl border border-white/10 bg-gradient-to-br 
            from-white/10 to-white/5 p-4 backdrop-blur-sm">

            <h1 className="mb-2 text-2xl font-bold text-white">Welcome Back</h1>
            <p className="mb-6 text-muted-foreground">Sign in to your Skillify account</p>

            {error && (
              <div className="mb-4 flex items-center gap-3 rounded-lg border 
                border-red-500/50 bg-red-500/10 p-4 text-sm text-red-400">
                <div className="h-2 w-2 rounded-full bg-red-400" />
                {error}
              </div>
            )}

            <form onSubmit={handleSubmit} className="space-y-3">

              {/* Email */}
              <div>
                <label htmlFor="email" className="block text-sm font-medium text-foreground mb-2">
                  Email Address
                </label>
                <div className="relative">
                  <Mail className="absolute left-3 top-1/2 h-5 w-5 -translate-y-1/2 
                    text-muted-foreground" />
                  <input
                    id="email"
                    type="email"
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                    placeholder="abc@gmail.com"
                    className="w-full rounded-lg border border-white/10 bg-white/5 
                      py-3 pl-10 pr-4 text-foreground placeholder-muted-foreground 
                      focus:border-cyan-400/50 focus:bg-white/10 focus:outline-none 
                      focus:ring-2 focus:ring-cyan-400/30"
                  />
                </div>
              </div>

              {/* Password */}
              <div>
                <label htmlFor="password" className="block text-sm font-medium 
                  text-foreground mb-2">
                  Password
                </label>
                <div className="relative">
                  <Lock className="absolute left-3 top-1/2 h-5 w-5 -translate-y-1/2 
                    text-muted-foreground" />
                  <input
                    id="password"
                    type="password"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    placeholder="••••••••"
                    className="w-full rounded-lg border border-white/10 bg-white/5 
                      py-3 pl-10 pr-4 text-foreground placeholder-muted-foreground 
                      focus:border-cyan-400/50 focus:bg-white/10 focus:outline-none 
                      focus:ring-2 focus:ring-cyan-400/30"
                  />
                </div>
              </div>

              {/* Remember + Forgot */}
              <div className="flex items-center justify-between text-sm">
                <label className="flex items-center gap-2 text-muted-foreground cursor-pointer">
                  <input type="checkbox" className="rounded" />
                  Remember me
                </label>
                <a href="#" className="text-cyan-400 transition hover:text-cyan-300">
                  Forgot password?
                </a>
              </div>

              {/* Submit */}
              <button
                type="submit"
                disabled={isLoading}
                className="btn-glow w-full flex items-center justify-center gap-2 
                  px-6 py-3 text-base font-semibold uppercase tracking-[0.3em]"
              >
                {isLoading ? "Signing In..." : "Sign In"}
                {!isLoading && <ArrowRight className="h-4 w-4" />}
              </button>
            </form>

            <div className="my-6 flex items-center gap-4">
              <div className="h-px flex-1 bg-white/10" />
              <span className="text-xs text-muted-foreground">OR</span>
              <div className="h-px flex-1 bg-white/10" />
            </div>

            {/* OAuth */}
            <div className="space-y-3">
              <button className="w-full rounded-lg border border-white/10 bg-white/5 
                px-4 py-3 font-medium text-foreground hover:border-white/30 hover:bg-white/10">
                Sign in with Google
              </button>
              
            </div>
          </div>

          <p className="mt-6 text-center text-sm text-muted-foreground">
            Don't have an account?{" "}
            <Link to="/signup" className="font-semibold text-cyan-400 hover:text-cyan-300">
              Sign up
            </Link>
          </p>
        </div>
      </div>
    </div>
  );
}
