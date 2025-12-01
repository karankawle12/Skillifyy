import { useState } from "react";
import MainLayout from "@/components/layout/MainLayout";
import Reveal from "@/components/ui/reveal";
import { BookOpen, Play, Plus } from "lucide-react";

type Course = {
  id: number;
  title: string;
  description: string;
  platform: string;
  difficulty: "Beginner" | "Intermediate" | "Advanced";
  category: string;
  thumbnail: string;
  color: string;
};

const courses: Record<string, Course[]> = {
  "machine-learning": [
    {
      id: 1,
      title: "Machine Learning Fundamentals",
      description: "Learn the basics of ML algorithms and how they work",
      platform: "Coursera",
      difficulty: "Beginner",
      category: "Fundamentals",
      thumbnail: "📚",
      color: "from-blue-500/20 to-cyan-500/10",
    },
    {
      id: 2,
      title: "Python for Machine Learning",
      description: "Master Python programming for ML applications",
      platform: "Udemy",
      difficulty: "Beginner",
      category: "Fundamentals",
      thumbnail: "🐍",
      color: "from-green-500/20 to-cyan-500/10",
    },
    {
      id: 3,
      title: "Deep Learning with TensorFlow",
      description: "Build neural networks using TensorFlow and Keras",
      platform: "Coursera",
      difficulty: "Intermediate",
      category: "Advanced Topics",
      thumbnail: "🧠",
      color: "from-purple-500/20 to-pink-500/10",
    },
    {
      id: 4,
      title: "Advanced ML Algorithms",
      description: "Explore complex ML algorithms and their applications",
      platform: "YouTube",
      difficulty: "Advanced",
      category: "Advanced Topics",
      thumbnail: "🎯",
      color: "from-red-500/20 to-orange-500/10",
    },
    {
      id: 5,
      title: "Natural Language Processing",
      description: "Learn NLP techniques for text analysis and processing",
      platform: "Udemy",
      difficulty: "Intermediate",
      category: "Specialized",
      thumbnail: "💬",
      color: "from-indigo-500/20 to-cyan-500/10",
    },
    {
      id: 6,
      title: "Computer Vision Mastery",
      description: "Build image processing and recognition systems",
      platform: "Coursera",
      difficulty: "Intermediate",
      category: "Specialized",
      thumbnail: "👁️",
      color: "from-yellow-500/20 to-orange-500/10",
    },
  ],
  "web-development": [
    {
      id: 1,
      title: "HTML & CSS Fundamentals",
      description: "Master the foundations of web development",
      platform: "Udemy",
      difficulty: "Beginner",
      category: "Fundamentals",
      thumbnail: "🏗️",
      color: "from-blue-500/20 to-cyan-500/10",
    },
    {
      id: 2,
      title: "JavaScript Essentials",
      description: "Learn JavaScript from basics to intermediate level",
      platform: "Codecademy",
      difficulty: "Beginner",
      category: "Fundamentals",
      thumbnail: "⚙️",
      color: "from-yellow-500/20 to-orange-500/10",
    },
    {
      id: 3,
      title: "React.js Complete Guide",
      description: "Build modern web apps with React and its ecosystem",
      platform: "Udemy",
      difficulty: "Intermediate",
      category: "Frameworks",
      thumbnail: "⚛️",
      color: "from-cyan-500/20 to-blue-500/10",
    },
    {
      id: 4,
      title: "Advanced CSS & Responsive Design",
      description: "Create responsive and beautiful web layouts",
      platform: "Coursera",
      difficulty: "Intermediate",
      category: "Fundamentals",
      thumbnail: "🎨",
      color: "from-pink-500/20 to-purple-500/10",
    },
    {
      id: 5,
      title: "Backend Development with Node.js",
      description: "Build scalable backend services with Node.js",
      platform: "Udemy",
      difficulty: "Intermediate",
      category: "Backend",
      thumbnail: "🔧",
      color: "from-green-500/20 to-cyan-500/10",
    },
    {
      id: 6,
      title: "Full-Stack Web Development",
      description: "Become a full-stack developer with modern tools",
      platform: "Coursera",
      difficulty: "Advanced",
      category: "Advanced Topics",
      thumbnail: "🚀",
      color: "from-purple-500/20 to-pink-500/10",
    },
  ],
};

export default function Recommendations() {
  const [filter, setFilter] = useState<string>("all");
  const domain = (localStorage.getItem("selected_domain") || "machine-learning") as keyof typeof courses;
  const domainTitle = domain === "machine-learning" ? "Machine Learning" : "Web Development";
  const domainCourses = courses[domain] || [];

  const categories = ["all", ...new Set(domainCourses.map((c) => c.category))];
  const filteredCourses = filter === "all" ? domainCourses : domainCourses.filter((c) => c.category === filter);

  return (
    <MainLayout>
      <div className="flex-1 space-y-8 p-6 lg:p-8">
        <Reveal className="space-y-4" delay={0}>
          <h1 className="text-4xl font-bold text-white">
            Recommended Courses for {domainTitle}
          </h1>
          <p className="text-muted-foreground">
            Based on your quiz performance and learning goals
          </p>
        </Reveal>

        {/* Filter Buttons */}
        <Reveal className="flex flex-wrap gap-3" delay={50}>
          {categories.map((cat) => (
            <button
              key={cat}
              onClick={() => setFilter(cat)}
              className={`px-4 py-2 rounded-full text-sm font-medium transition ${
                filter === cat
                  ? "bg-gradient-to-r from-cyan-500/30 to-purple-500/20 text-white border border-cyan-400/30"
                  : "border border-white/10 text-muted-foreground hover:text-foreground hover:border-white/30"
              }`}
            >
              {cat.charAt(0).toUpperCase() + cat.slice(1)}
            </button>
          ))}
        </Reveal>

        {/* Courses Grid */}
        <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
          {filteredCourses.map((course, index) => (
            <Reveal
              key={course.id}
              className={`group relative overflow-hidden rounded-2xl border border-white/10 bg-gradient-to-br ${course.color} p-6 backdrop-blur-sm transition duration-300 hover:border-cyan-400/50 hover:bg-white/15 hover:-translate-y-1`}
              delay={100 + index * 50}
            >
              <div className="absolute inset-0 opacity-0 transition duration-300 group-hover:opacity-100 -z-10 bg-gradient-to-br from-cyan-500/10 to-purple-500/10 blur-xl" />

              <div className="flex items-start justify-between mb-4">
                <span className="text-5xl">{course.thumbnail}</span>
                <span
                  className={`text-xs font-semibold px-3 py-1 rounded-full ${
                    course.difficulty === "Beginner"
                      ? "bg-green-500/20 text-green-400"
                      : course.difficulty === "Intermediate"
                        ? "bg-yellow-500/20 text-yellow-400"
                        : "bg-red-500/20 text-red-400"
                  }`}
                >
                  {course.difficulty}
                </span>
              </div>

              <h3 className="text-lg font-bold text-white mb-2">{course.title}</h3>
              <p className="text-sm text-muted-foreground mb-4">{course.description}</p>

              <div className="flex items-center justify-between text-xs text-muted-foreground mb-4">
                <span>{course.platform}</span>
                <span>{course.category}</span>
              </div>

              <div className="flex gap-2">
                <button className="flex-1 flex items-center justify-center gap-2 rounded-lg bg-cyan-500/30 px-3 py-2 text-sm font-medium text-cyan-400 transition hover:bg-cyan-500/50">
                  <Play className="h-4 w-4" />
                  Learn
                </button>
                <button className="flex-1 flex items-center justify-center gap-2 rounded-lg border border-white/10 bg-white/5 px-3 py-2 text-sm font-medium text-foreground transition hover:border-white/30 hover:bg-white/10">
                  <Plus className="h-4 w-4" />
                  Save
                </button>
              </div>
            </Reveal>
          ))}
        </div>
      </div>
    </MainLayout>
  );
}
