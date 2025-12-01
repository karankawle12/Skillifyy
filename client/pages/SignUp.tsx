import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { Mail, Lock, User, ArrowRight } from "lucide-react";
import SkillifyLogo from "@/components/ui/skillify-logo";

export default function SignUp() {
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [error, setError] = useState("");
  const navigate = useNavigate();

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setError("");

    if (!name || !email || !password || !confirmPassword) {
      return setError("Please fill all fields.");
    }

    if (!email.includes("@")) {
      return setError("Enter a valid email.");
    }

    if (password !== confirmPassword) {
      return setError("Passwords do not match.");
    }

    localStorage.setItem("auth_token", "signup_token_" + Date.now());
    localStorage.setItem("user_email", email);
    localStorage.setItem("user_name", name);

    navigate("/dashboard");
  };

  return (
    <div className="relative flex min-h-screen bg-background">

      {/* Background Glow */}
      <div className="pointer-events-none fixed inset-0 -z-10 opacity-40 
         [background-image:radial-gradient(circle_at_top_left,rgba(0,255,255,0.12),transparent_45%),radial-gradient(circle_at_bottom_right,rgba(127,0,255,0.12),transparent_45%)]" 
      />

      {/* Left Section */}
      <div className="hidden flex-1 flex-col justify-between bg-gradient-to-br 
        from-purple-900/30 via-transparent to-cyan-900/20 p-12 lg:flex"
      >
        <div className="flex items-center gap-3">
          <div className="inline-flex h-12 w-12 items-center justify-center 
            rounded-full border border-white/10 shadow-glow"
          >
            <SkillifyLogo className="h-10 w-10" />
          </div>
          <span className="text-2xl font-bold uppercase tracking-wider text-white">
            Skillify
          </span>
        </div>

        <div className="max-w-sm space-y-8">
          <h2 className="text-4xl font-bold text-white leading-tight">
            Start Your Learning Journey Today
          </h2>

          <p className="text-lg text-muted-foreground">
            Join thousands of learners unlocking their potential with AI-powered skill development.
          </p>

          <ul className="space-y-4 text-foreground">
            <li className="flex items-center gap-3">
              <span className="text-cyan-400 text-xl">⚡</span> AI-Powered Assessments
            </li>
            <li className="flex items-center gap-3">
              <span className="text-purple-400 text-xl">✔</span> Personalized Learning Paths
            </li>
            <li className="flex items-center gap-3">
              <span className="text-cyan-400 text-xl">📈</span> Progress Tracking
            </li>
          </ul>
        </div>

        <p className="text-sm text-muted-foreground">
          © 2025 Skillify. All rights reserved.
        </p>
      </div>

      {/* Right Section — Form */}
      <div className="flex flex-1 items-center justify-center px-6 py-12 sm:px-12 
         min-h-screen overflow-y-auto"
      >
        <div className="w-full max-w-md">
          
          {/* Mobile Logo */}
          <div className="mb-8 flex items-center justify-center lg:hidden">
            <Link to="/" className="flex items-center gap-2 hover:opacity-80">
              <div className="inline-flex h-10 w-10 items-center justify-center 
                rounded-full border border-white/10 shadow-glow"
              >
                <SkillifyLogo className="h-8 w-8" />
              </div>
              <span className="text-xl font-bold uppercase tracking-wide text-white">
                Skillify
              </span>
            </Link>
          </div>

          {/* Form Card */}
          <div className="rounded-2xl border border-white/10 bg-gradient-to-br 
            from-white/10 to-white/5 p-4 backdrop-blur-sm">
            
            <h1 className="text-3xl font-bold text-white mb-2">Create Account</h1>
            <p className="text-muted-foreground mb-6">
              Join Skillify and start learning smarter.
            </p>

            {error && (
              <div className="mb-4 rounded-lg border border-red-500/50 bg-red-500/10 p-4 
                 text-sm text-red-400"
              >
                {error}
              </div>
            )}

            {/* Form */}
            <form onSubmit={handleSubmit} className="space-y-3">

              {/* Name */}
              <div>
                <label className="block text-sm font-medium mb-2 text-white">Full Name</label>
                <div className="relative">
                  <User className="absolute left-3 top-1/2 h-5 w-5 -translate-y-1/2 
                    text-muted-foreground" 
                  />
                  <input
                    type="text"
                    value={name}
                    onChange={(e) => setName(e.target.value)}
                    placeholder="Varad Kulkarni"
                    className="w-full rounded-lg border border-white/10 bg-white/5 py-3 pl-10 pr-4 
                      text-foreground placeholder-muted-foreground focus:border-cyan-400/50 
                      focus:bg-white/10 focus:ring-2 focus:ring-cyan-400/30"
                  />
                </div>
              </div>

              {/* Email */}
              <div>
                <label className="block text-sm font-medium mb-2 text-white">Email Address</label>
                <div className="relative">
                  <Mail className="absolute left-3 top-1/2 h-5 w-5 -translate-y-1/2 text-muted-foreground" />
                  <input
                    type="email"
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                    placeholder="abc@gmail.com"
                    className="w-full rounded-lg border border-white/10 bg-white/5 py-3 pl-10 pr-4 
                      text-foreground placeholder-muted-foreground focus:border-cyan-400/50 
                      focus:bg-white/10 focus:ring-2 focus:ring-cyan-400/30"
                  />
                </div>
              </div>

              {/* Password */}
              <div>
                <label className="block text-sm font-medium mb-2 text-white">Password</label>
                <div className="relative">
                  <Lock className="absolute left-3 top-1/2 h-5 w-5 -translate-y-1/2 text-muted-foreground" />
                  <input
                    type="password"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    placeholder="••••••••"
                    className="w-full rounded-lg border border-white/10 bg-white/5 py-3 pl-10 pr-4 
                      text-foreground placeholder-muted-foreground focus:border-cyan-400/50 
                      focus:bg-white/10 focus:ring-2 focus:ring-cyan-400/30"
                  />
                </div>
              </div>

              {/* Confirm Password */}
              <div>
                <label className="block text-sm font-medium mb-2 text-white">Confirm Password</label>
                <div className="relative">
                  <Lock className="absolute left-3 top-1/2 h-5 w-5 -translate-y-1/2 text-muted-foreground" />
                  <input
                    type="password"
                    value={confirmPassword}
                    onChange={(e) => setConfirmPassword(e.target.value)}
                    placeholder="••••••••"
                    className="w-full rounded-lg border border-white/10 bg-white/5 py-3 pl-10 pr-4 
                      text-foreground placeholder-muted-foreground focus:border-cyan-400/50 
                      focus:bg-white/10 focus:ring-2 focus:ring-cyan-400/30"
                  />
                </div>
              </div>

              {/* Terms */}
              <label className="flex items-center gap-2 text-muted-foreground text-sm cursor-pointer">
                <input type="checkbox" />
                I agree to the  
                <span className="text-cyan-400">Terms of Service</span>
                and  
                <span className="text-cyan-400">Privacy Policy</span>.
              </label>

              {/* Submit Button */}
              <button
                type="submit"
                className="btn-glow w-full flex items-center justify-center gap-2 px-6 py-3 
                  text-base font-semibold uppercase tracking-[0.3em]"
              >
                Get Started <ArrowRight className="h-4 w-4" />
              </button>
            </form>

            {/* Divider */}
            <div className="my-6 flex items-center gap-4">
              <div className="h-px flex-1 bg-white/10"></div>
              <span className="text-xs text-muted-foreground">OR</span>
              <div className="h-px flex-1 bg-white/10"></div>
            </div>

            {/* OAuth */}
            <div className="space-y-3">
              <button className="w-full rounded-lg border border-white/10 bg-white/5 px-4 py-3 
                font-medium text-foreground hover:border-white/30 hover:bg-white/10"
              >
                Sign up with Google
              </button>

              
            </div>
          </div>

          <p className="mt-6 text-center text-sm text-muted-foreground">
            Already have an account?{" "}
            <Link to="/login" className="font-semibold text-cyan-400 hover:text-cyan-300">
              Sign in
            </Link>
          </p>
        </div>
      </div>
    </div>
  );
}
