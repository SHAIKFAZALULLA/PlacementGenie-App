from dataclasses import dataclass


@dataclass(frozen=True)
class SkillDefinition:
    name: str
    category: str
    aliases: tuple[str, ...]


SKILL_TAXONOMY: tuple[SkillDefinition, ...] = (
    # ------------------------------------------------------------------
    # Programming languages
    # ------------------------------------------------------------------
    SkillDefinition(
        name="Python",
        category="programming_language",
        aliases=(
            "python",
            "python 3",
            "python3",
            "python programming",
        ),
    ),
    SkillDefinition(
        name="Java",
        category="programming_language",
        aliases=(
            "java",
            "java programming",
        ),
    ),
    SkillDefinition(
        name="JavaScript",
        category="programming_language",
        aliases=(
            "javascript",
            "js",
        ),
    ),
    SkillDefinition(
        name="TypeScript",
        category="programming_language",
        aliases=(
            "typescript",
            "ts",
        ),
    ),
    SkillDefinition(
        name="C",
        category="programming_language",
        aliases=(
            "c programming",
        ),
    ),
    SkillDefinition(
        name="C++",
        category="programming_language",
        aliases=(
            "c++",
            "cpp",
            "c plus plus",
        ),
    ),
    SkillDefinition(
        name="C#",
        category="programming_language",
        aliases=(
            "c#",
            "c sharp",
        ),
    ),
    SkillDefinition(
        name="Go",
        category="programming_language",
        aliases=(
            "golang",
            "go programming",
        ),
    ),
    SkillDefinition(
        name="Rust",
        category="programming_language",
        aliases=(
            "rust programming",
        ),
    ),
    SkillDefinition(
        name="R",
        category="programming_language",
        aliases=(
            "r programming",
            "r language",
        ),
    ),

    # ------------------------------------------------------------------
    # Backend / APIs
    # ------------------------------------------------------------------
    SkillDefinition(
        name="FastAPI",
        category="backend",
        aliases=(
            "fastapi",
            "fast api",
        ),
    ),
    SkillDefinition(
        name="Django",
        category="backend",
        aliases=(
            "django",
        ),
    ),
    SkillDefinition(
        name="Flask",
        category="backend",
        aliases=(
            "flask",
        ),
    ),
    SkillDefinition(
        name="Node.js",
        category="backend",
        aliases=(
            "node.js",
            "nodejs",
            "node js",
        ),
    ),
    SkillDefinition(
        name="Express.js",
        category="backend",
        aliases=(
            "express.js",
            "expressjs",
            "express js",
        ),
    ),
    SkillDefinition(
        name="REST API",
        category="api",
        aliases=(
            "rest api",
            "rest apis",
            "restful api",
            "restful apis",
            "rest services",
        ),
    ),
    SkillDefinition(
        name="GraphQL",
        category="api",
        aliases=(
            "graphql",
        ),
    ),

    # ------------------------------------------------------------------
    # Frontend
    # ------------------------------------------------------------------
    SkillDefinition(
        name="React",
        category="frontend",
        aliases=(
            "react",
            "react.js",
            "reactjs",
        ),
    ),
    SkillDefinition(
        name="Next.js",
        category="frontend",
        aliases=(
            "next.js",
            "nextjs",
            "next js",
        ),
    ),
    SkillDefinition(
        name="Angular",
        category="frontend",
        aliases=(
            "angular",
            "angular.js",
            "angularjs",
        ),
    ),
    SkillDefinition(
        name="Vue.js",
        category="frontend",
        aliases=(
            "vue",
            "vue.js",
            "vuejs",
        ),
    ),
    SkillDefinition(
        name="HTML",
        category="frontend",
        aliases=(
            "html",
            "html5",
        ),
    ),
    SkillDefinition(
        name="CSS",
        category="frontend",
        aliases=(
            "css",
            "css3",
        ),
    ),
    SkillDefinition(
        name="Tailwind CSS",
        category="frontend",
        aliases=(
            "tailwind",
            "tailwind css",
        ),
    ),

    # ------------------------------------------------------------------
    # Databases
    # ------------------------------------------------------------------
    SkillDefinition(
        name="PostgreSQL",
        category="database",
        aliases=(
            "postgresql",
            "postgres",
            "postgres db",
            "postgresql database",
        ),
    ),
    SkillDefinition(
        name="MySQL",
        category="database",
        aliases=(
            "mysql",
            "mysql database",
        ),
    ),
    SkillDefinition(
        name="MongoDB",
        category="database",
        aliases=(
            "mongodb",
            "mongo db",
            "mongo",
        ),
    ),
    SkillDefinition(
        name="SQLite",
        category="database",
        aliases=(
            "sqlite",
            "sqlite3",
        ),
    ),
    SkillDefinition(
        name="Redis",
        category="database",
        aliases=(
            "redis",
            "redis cache",
        ),
    ),
    SkillDefinition(
        name="SQL",
        category="database",
        aliases=(
            "sql",
            "structured query language",
        ),
    ),

    # ------------------------------------------------------------------
    # Data Science / ML / AI
    # ------------------------------------------------------------------
    SkillDefinition(
        name="Machine Learning",
        category="machine_learning",
        aliases=(
            "machine learning",
            "machine-learning",
            "ml",
        ),
    ),
    SkillDefinition(
        name="Deep Learning",
        category="machine_learning",
        aliases=(
            "deep learning",
            "deep-learning",
            "dl",
        ),
    ),
    SkillDefinition(
        name="Natural Language Processing",
        category="artificial_intelligence",
        aliases=(
            "natural language processing",
            "nlp",
        ),
    ),
    SkillDefinition(
        name="Computer Vision",
        category="artificial_intelligence",
        aliases=(
            "computer vision",
            "cv",
        ),
    ),
    SkillDefinition(
        name="Artificial Intelligence",
        category="artificial_intelligence",
        aliases=(
            "artificial intelligence",
            "ai",
        ),
    ),
    SkillDefinition(
        name="Scikit-learn",
        category="machine_learning",
        aliases=(
            "scikit-learn",
            "scikit learn",
            "sklearn",
        ),
    ),
    SkillDefinition(
        name="TensorFlow",
        category="machine_learning",
        aliases=(
            "tensorflow",
            "tensorflow framework",
        ),
    ),
    SkillDefinition(
        name="PyTorch",
        category="machine_learning",
        aliases=(
            "pytorch",
            "torch",
        ),
    ),
    SkillDefinition(
        name="Pandas",
        category="data_science",
        aliases=(
            "pandas",
        ),
    ),
    SkillDefinition(
        name="NumPy",
        category="data_science",
        aliases=(
            "numpy",
            "numpy library",
        ),
    ),

    # ------------------------------------------------------------------
    # Cloud / DevOps
    # ------------------------------------------------------------------
    SkillDefinition(
        name="Docker",
        category="devops",
        aliases=(
            "docker",
            "docker containers",
            "containerization",
        ),
    ),
    SkillDefinition(
        name="Kubernetes",
        category="devops",
        aliases=(
            "kubernetes",
            "k8s",
        ),
    ),
    SkillDefinition(
        name="Git",
        category="development_tools",
        aliases=(
            "git",
            "git version control",
        ),
    ),
    SkillDefinition(
        name="GitHub",
        category="development_tools",
        aliases=(
            "github",
            "github repository",
        ),
    ),
    SkillDefinition(
        name="GitLab",
        category="development_tools",
        aliases=(
            "gitlab",
        ),
    ),
    SkillDefinition(
        name="GitHub Actions",
        category="devops",
        aliases=(
            "github actions",
            "github action",
        ),
    ),
    SkillDefinition(
        name="AWS",
        category="cloud",
        aliases=(
            "aws",
            "amazon web services",
        ),
    ),
    SkillDefinition(
        name="Microsoft Azure",
        category="cloud",
        aliases=(
            "azure",
            "microsoft azure",
        ),
    ),
    SkillDefinition(
        name="Google Cloud",
        category="cloud",
        aliases=(
            "google cloud",
            "gcp",
            "google cloud platform",
        ),
    ),

    # ------------------------------------------------------------------
    # Software engineering
    # ------------------------------------------------------------------
    SkillDefinition(
        name="Object-Oriented Programming",
        category="software_engineering",
        aliases=(
            "object oriented programming",
            "object-oriented programming",
            "oop",
        ),
    ),
    SkillDefinition(
        name="Data Structures",
        category="computer_science",
        aliases=(
            "data structures",
            "data structure",
        ),
    ),
    SkillDefinition(
        name="Algorithms",
        category="computer_science",
        aliases=(
            "algorithms",
            "algorithm design",
        ),
    ),
        SkillDefinition(
        name="Algorithms",
        category="computer_science",
        aliases=(
            "algorithms",
            "algorithm design",
        ),
    ),
)