from dataclasses import dataclass


@dataclass(frozen=True)
class InterviewQuestionDefinition:
    id: str
    role: str
    category: str
    difficulty: str
    question: str
    focus_areas: tuple[str, ...]


INTERVIEW_QUESTIONS = (
    InterviewQuestionDefinition("backend-001", "Backend Developer", "technical", "easy", "Explain how a REST API works.", ("HTTP", "resources", "status codes")),
    InterviewQuestionDefinition("backend-002", "Backend Developer", "technical", "medium", "How would you design a reliable CRUD API?", ("validation", "database", "errors")),
    InterviewQuestionDefinition("backend-003", "Backend Developer", "technical", "medium", "What is dependency injection and why is it useful?", ("coupling", "testability", "design")),
    InterviewQuestionDefinition("backend-004", "Backend Developer", "technical", "hard", "How would you improve the performance of a slow database-backed API?", ("indexes", "query plans", "caching")),
    InterviewQuestionDefinition("backend-005", "Backend Developer", "behavioral", "medium", "Describe a difficult backend bug you solved and how you approached it.", ("debugging", "communication", "ownership")),
    InterviewQuestionDefinition("frontend-001", "Frontend Developer", "technical", "easy", "Explain the difference between state and props in React.", ("React", "state", "components")),
    InterviewQuestionDefinition("frontend-002", "Frontend Developer", "technical", "medium", "How do you handle loading, error, and empty states in a frontend application?", ("UX", "async", "state")),
    InterviewQuestionDefinition("frontend-003", "Frontend Developer", "technical", "hard", "How would you optimize a React application with unnecessary re-renders?", ("profiling", "memoization", "component design")),
    InterviewQuestionDefinition("frontend-004", "Frontend Developer", "behavioral", "medium", "Describe a time you received critical feedback on a user interface.", ("feedback", "iteration", "communication")),
    InterviewQuestionDefinition("Full Stack Developer-001", "Full Stack Developer", "technical", "medium", "How would you design communication between a React frontend and FastAPI backend?", ("REST", "CORS", "validation")),
    InterviewQuestionDefinition("software-001", "Software Engineer", "technical", "easy", "How do you approach breaking a software problem into smaller, testable components?", ("requirements", "decomposition", "testing")),
    InterviewQuestionDefinition("software-002", "Software Engineer", "technical", "medium", "How would you design a maintainable service that needs to evolve as requirements change?", ("modularity", "interfaces", "testing")),
    InterviewQuestionDefinition("software-003", "Software Engineer", "technical", "medium", "How do you investigate a production issue when you do not immediately know the root cause?", ("logs", "reproduction", "observability")),
    InterviewQuestionDefinition("software-004", "Software Engineer", "behavioral", "medium", "Describe a software project where you had to make an important engineering trade-off.", ("trade-offs", "communication", "ownership")),
    InterviewQuestionDefinition("software-005", "Software Engineer", "system_design", "hard", "How would you design a scalable web application for a rapidly growing number of users?", ("scaling", "availability", "caching")),
    InterviewQuestionDefinition("data-001", "Data Analyst", "technical", "easy", "What is the difference between WHERE and HAVING in SQL?", ("SQL", "aggregation", "filtering")),
    InterviewQuestionDefinition("data-002", "Data Analyst", "technical", "medium", "How would you investigate an unexpected change in a business metric?", ("data quality", "segmentation", "hypotheses")),
    InterviewQuestionDefinition("ds-001", "Data Scientist", "technical", "medium", "Explain overfitting and three ways to reduce it.", ("generalization", "validation", "regularization")),
    InterviewQuestionDefinition("ds-002", "Data Scientist", "technical", "hard", "How would you evaluate a classification model for an imbalanced dataset?", ("precision", "recall", "ROC/PR")),
    InterviewQuestionDefinition("ml-001", "ML Engineer", "technical", "medium", "What considerations matter when deploying a machine-learning model as an API?", ("latency", "versioning", "monitoring")),
    InterviewQuestionDefinition("devops-001", "DevOps Engineer", "technical", "medium", "Explain the purpose of CI/CD and a safe deployment strategy.", ("automation", "testing", "rollback")),
    InterviewQuestionDefinition("cloud-001", "Cloud Engineer", "technical", "medium", "How would you design a highly available web service in the cloud?", ("availability", "scaling", "networking")),
)
