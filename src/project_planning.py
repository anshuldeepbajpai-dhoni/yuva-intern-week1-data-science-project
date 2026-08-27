"""
Week 1 - Data Science Project Planning and Strategy Design

Project:
Customer Churn Prediction System

Purpose:
This script represents the planned Python architecture for a
data science project. No real dataset is required for Week 1.
"""

from dataclasses import dataclass, field
from typing import List, Dict


# ============================================================
# 1. PROJECT CONFIGURATION
# ============================================================

@dataclass
class ProjectConfig:
    name: str
    domain: str
    problem: str
    objective: str
    total_hours: int


project = ProjectConfig(
    name="Customer Churn Prediction System",
    domain="Data Science / Customer Analytics",
    problem="Predict customers who are likely to discontinue a service.",
    objective=(
        "Build a data science pipeline that analyzes customer behavior "
        "and predicts the probability of customer churn."
    ),
    total_hours=32
)


# ============================================================
# 2. PROJECT SCOPE
# ============================================================

IN_SCOPE = [
    "Customer data collection",
    "Data quality assessment",
    "Data cleaning and preprocessing",
    "Exploratory Data Analysis",
    "Feature engineering",
    "Machine learning model development",
    "Model evaluation",
    "Business-oriented insights",
    "Documentation and visualization"
]

OUT_OF_SCOPE = [
    "Real-time production deployment",
    "Automated customer communication",
    "Payment processing",
    "CRM replacement",
    "Large-scale distributed computing",
    "Autonomous business decision-making"
]


# ============================================================
# 3. DATA SCIENCE METHODOLOGY
# ============================================================

METHODOLOGY = [
    {
        "stage": "1. Problem Definition",
        "activities": [
            "Understand the business problem",
            "Define churn",
            "Identify project objectives",
            "Define success criteria"
        ]
    },
    {
        "stage": "2. Data Collection",
        "activities": [
            "Collect customer demographic data",
            "Collect subscription information",
            "Collect usage behavior",
            "Collect transaction history",
            "Collect historical churn labels"
        ]
    },
    {
        "stage": "3. Data Cleaning",
        "activities": [
            "Handle missing values",
            "Remove duplicate records",
            "Detect invalid values",
            "Handle outliers",
            "Correct data types"
        ]
    },
    {
        "stage": "4. Exploratory Data Analysis",
        "activities": [
            "Analyze distributions",
            "Study churn patterns",
            "Analyze categorical variables",
            "Identify correlations",
            "Visualize important relationships"
        ]
    },
    {
        "stage": "5. Feature Engineering",
        "activities": [
            "Encode categorical variables",
            "Scale numerical features",
            "Create behavioral features",
            "Remove irrelevant variables",
            "Select important predictors"
        ]
    },
    {
        "stage": "6. Model Development",
        "activities": [
            "Create train-test split",
            "Train baseline model",
            "Train multiple candidate models",
            "Tune hyperparameters",
            "Compare model performance"
        ]
    },
    {
        "stage": "7. Evaluation",
        "activities": [
            "Calculate accuracy",
            "Calculate precision",
            "Calculate recall",
            "Calculate F1-score",
            "Analyze confusion matrix",
            "Evaluate ROC-AUC"
        ]
    },
    {
        "stage": "8. Business Insights",
        "activities": [
            "Identify high-risk customers",
            "Identify major churn drivers",
            "Recommend retention strategies",
            "Estimate potential business impact"
        ]
    }
]


# ============================================================
# 4. TOOLS AND LIBRARIES
# ============================================================

TOOLS = {
    "Programming Language": "Python",
    "Data Manipulation": ["Pandas", "NumPy"],
    "Visualization": ["Matplotlib", "Seaborn"],
    "Machine Learning": ["Scikit-learn"],
    "Development": ["Jupyter Notebook", "VS Code"],
    "Version Control": ["Git", "GitHub"],
    "Documentation": ["Microsoft Word / DOCX"],
    "Optional Deployment": ["Streamlit"]
}


# ============================================================
# 5. PROJECT TIMELINE
# ============================================================

TIMELINE = [
    ("Problem Definition & Planning", 3),
    ("Data Collection Strategy", 3),
    ("Data Cleaning Strategy", 4),
    ("Exploratory Data Analysis", 5),
    ("Feature Engineering", 4),
    ("Model Development", 5),
    ("Model Evaluation", 3),
    ("Business Insights", 2),
    ("Documentation & Presentation", 3)
]

assert sum(hours for _, hours in TIMELINE) == project.total_hours


# ============================================================
# 6. EXPECTED MODELS
# ============================================================

MODELS = [
    {
        "model": "Logistic Regression",
        "purpose": "Baseline classification model",
        "advantage": "Simple and interpretable"
    },
    {
        "model": "Decision Tree",
        "purpose": "Non-linear classification",
        "advantage": "Easy to interpret"
    },
    {
        "model": "Random Forest",
        "purpose": "Ensemble classification",
        "advantage": "Robust and handles complex relationships"
    },
    {
        "model": "Gradient Boosting",
        "purpose": "Advanced classification",
        "advantage": "Strong predictive performance"
    }
]


# ============================================================
# 7. EVALUATION METRICS
# ============================================================

EVALUATION_METRICS = {
    "Accuracy": "Overall percentage of correct predictions",
    "Precision": "Percentage of predicted churners who actually churn",
    "Recall": "Percentage of actual churners correctly identified",
    "F1 Score": "Harmonic mean of precision and recall",
    "ROC-AUC": "Measures ranking ability across classification thresholds"
}


# ============================================================
# 8. POTENTIAL CHALLENGES
# ============================================================

CHALLENGES = [
    {
        "challenge": "Missing Data",
        "risk": "Can reduce model reliability",
        "mitigation": "Use appropriate imputation strategies"
    },
    {
        "challenge": "Class Imbalance",
        "risk": "Model may ignore minority churn class",
        "mitigation": "Use class weights, resampling and appropriate metrics"
    },
    {
        "challenge": "Data Leakage",
        "risk": "Produces unrealistic model performance",
        "mitigation": "Separate training information from future information"
    },
    {
        "challenge": "Overfitting",
        "risk": "Model performs poorly on unseen data",
        "mitigation": "Cross-validation and regularization"
    },
    {
        "challenge": "Feature Quality",
        "risk": "Weak features reduce predictive performance",
        "mitigation": "Feature engineering and feature selection"
    },
    {
        "challenge": "Interpretability",
        "risk": "Business users may not trust predictions",
        "mitigation": "Use interpretable models and feature importance"
    }
]


# ============================================================
# 9. EXPECTED OUTCOMES
# ============================================================

EXPECTED_OUTCOMES = [
    "A clearly defined customer churn problem",
    "A structured end-to-end data science methodology",
    "A documented data preparation strategy",
    "An exploratory analysis framework",
    "A machine learning modeling strategy",
    "A model evaluation framework",
    "Identification of important churn factors",
    "Actionable customer retention recommendations",
    "A reusable Python project architecture"
]


# ============================================================
# 10. PROJECT PIPELINE
# ============================================================

def display_pipeline():
    """Display the planned data science workflow."""

    pipeline = [
        "Business Problem",
        "Data Collection",
        "Data Cleaning",
        "EDA",
        "Feature Engineering",
        "Model Training",
        "Model Evaluation",
        "Business Insights"
    ]

    print("\nDATA SCIENCE PROJECT PIPELINE")
    print("=" * 60)

    for index, stage in enumerate(pipeline, start=1):
        if index < len(pipeline):
            print(f"{index}. {stage} ->")
        else:
            print(f"{index}. {stage}")


# ============================================================
# 11. DISPLAY PROJECT INFORMATION
# ============================================================

def display_project_summary():

    print("=" * 70)
    print("WEEK 1 - DATA SCIENCE PROJECT PLANNING")
    print("=" * 70)

    print(f"\nProject Name : {project.name}")
    print(f"Domain       : {project.domain}")
    print(f"Total Hours  : {project.total_hours}")

    print("\nProblem:")
    print(project.problem)

    print("\nObjective:")
    print(project.objective)

    print("\nIN-SCOPE ACTIVITIES")
    print("-" * 30)

    for item in IN_SCOPE:
        print(f"- {item}")

    print("\nOUT-OF-SCOPE ACTIVITIES")
    print("-" * 30)

    for item in OUT_OF_SCOPE:
        print(f"- {item}")

    print("\nTIMELINE")
    print("-" * 30)

    for task, hours in TIMELINE:
        print(f"{task:<35} {hours} hours")

    print(f"\nTotal Planned Hours: {sum(hours for _, hours in TIMELINE)}")


# ============================================================
# 12. VALIDATION
# ============================================================

def validate_project_plan():

    total_hours = sum(hours for _, hours in TIMELINE)

    checks = {
        "Project name defined": bool(project.name),
        "Problem defined": bool(project.problem),
        "Objective defined": bool(project.objective),
        "Scope defined": bool(IN_SCOPE),
        "Out-of-scope defined": bool(OUT_OF_SCOPE),
        "Methodology defined": bool(METHODOLOGY),
        "Tools defined": bool(TOOLS),
        "Models defined": bool(MODELS),
        "Metrics defined": bool(EVALUATION_METRICS),
        "Challenges defined": bool(CHALLENGES),
        "Expected outcomes defined": bool(EXPECTED_OUTCOMES),
        "Timeline is 30-35 hours": 30 <= total_hours <= 35
    }

    print("\nPROJECT PLAN VALIDATION")
    print("=" * 60)

    for check, status in checks.items():
        print(f"{'PASS' if status else 'FAIL'} : {check}")

    return all(checks.values())


# ============================================================
# 13. MAIN PROGRAM
# ============================================================

if __name__ == "__main__":

    display_project_summary()

    display_pipeline()

    validation_status = validate_project_plan()

    print("\n" + "=" * 70)

    if validation_status:
        print("PROJECT PLAN STATUS: READY")
    else:
        print("PROJECT PLAN STATUS: REVIEW REQUIRED")

    print("=" * 70)