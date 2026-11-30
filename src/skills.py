"""Dictionary-based skill extraction.

SKILLS                 canonical skill -> aliases, matched case-insensitively
CASE_SENSITIVE_SKILLS  aliases that are also ordinary English words (React, Go, R, Excel...),
                       matched only when written exactly like this, to avoid false hits such as
                       "react to feedback" or "excel in teamwork"
SOFT_SKILLS            communication, leadership, etc. Off by default (see INCLUDE_SOFT_SKILLS)
"""

import re

# Soft skills appear on almost every resume and job description, so they add noise rather than
# ranking signal. Set to True if you want them counted as well.
INCLUDE_SOFT_SKILLS = False

SKILLS = {
    # ---------------- Programming languages ----------------
    "python": ["python", "python3"],
    "java": ["java"],
    "javascript": ["javascript", "js", "es6"],
    "typescript": ["typescript"],
    "c++": ["c++"],
    "c#": ["c#"],
    "c": ["c programming", "c language", "c/c++"],
    "sql": ["sql"],
    "html": ["html", "html5"],
    "css": ["css", "css3"],
    "php": ["php"],
    "ruby": ["ruby"],
    "kotlin": ["kotlin"],
    "scala": ["scala"],
    "perl": ["perl"],
    "matlab": ["matlab"],
    "dart": ["dart"],
    "lua": ["lua"],
    "bash": ["bash", "shell scripting", "shell script"],
    "powershell": ["powershell"],
    "vba": ["vba", "excel macros"],
    "solidity": ["solidity"],
    "assembly": ["assembly language"],
    "objective-c": ["objective-c"],
    "r": ["r programming", "rstudio"],

    # ---------------- Web: frontend ----------------
    "react": ["react.js", "reactjs"],
    "next.js": ["next.js", "nextjs"],
    "angular": ["angular", "angularjs", "angular.js"],
    "vue.js": ["vue", "vue.js", "vuejs"],
    "svelte": ["svelte", "sveltekit"],
    "jquery": ["jquery"],
    "redux": ["redux"],
    "bootstrap": ["bootstrap"],
    "tailwind": ["tailwind", "tailwind css"],
    "sass": ["sass", "scss"],
    "material ui": ["material ui", "material-ui"],
    "webpack": ["webpack"],
    "vite": ["vite"],
    "ajax": ["ajax"],
    "responsive design": ["responsive design", "responsive web design", "mobile-first"],
    "web accessibility": ["web accessibility", "wcag"],
    "frontend development": ["frontend development", "front-end development", "front end development"],
    "web development": ["web development"],

    # ---------------- Web: backend and APIs ----------------
    "node.js": ["node.js", "nodejs", "node"],
    "express": ["express.js", "expressjs"],
    "flask": ["flask"],
    "django": ["django"],
    "fastapi": ["fastapi"],
    "spring boot": ["spring boot", "spring framework", "spring mvc"],
    "laravel": ["laravel"],
    "ruby on rails": ["ruby on rails"],
    ".net": [".net", "dotnet", "asp.net", ".net core"],
    "nestjs": ["nestjs", "nest.js"],
    "rest api": ["rest api", "rest apis", "restful", "restful api", "restful apis"],
    "graphql": ["graphql"],
    "grpc": ["grpc"],
    "websockets": ["websocket", "websockets", "socket.io"],
    "microservices": ["microservices", "microservice"],
    "serverless": ["serverless", "aws lambda"],
    "api development": ["api development", "api design", "api integration"],
    "api testing": ["api testing"],
    "swagger": ["swagger", "openapi"],
    "authentication": ["oauth", "oauth2", "jwt", "json web token", "single sign-on", "sso"],
    "backend development": ["backend development", "back-end development", "back end development"],
    "full stack development": ["full stack development", "full-stack development"],
    "wordpress": ["wordpress"],
    "shopify": ["shopify", "woocommerce"],

    # ---------------- Databases ----------------
    "mongodb": ["mongodb", "mongo"],
    "postgresql": ["postgresql", "postgres"],
    "mysql": ["mysql"],
    "redis": ["redis"],
    "firebase": ["firebase"],
    "supabase": ["supabase"],
    "sqlite": ["sqlite"],
    "mariadb": ["mariadb"],
    "oracle": ["oracle database", "oracle db", "pl/sql", "oracle sql"],
    "sql server": ["sql server", "mssql", "t-sql"],
    "cassandra": ["cassandra"],
    "dynamodb": ["dynamodb"],
    "elasticsearch": ["elasticsearch", "elastic search", "opensearch"],
    "neo4j": ["neo4j"],
    "nosql": ["nosql"],
    "orm": ["orm", "sqlalchemy", "sequelize", "mongoose", "hibernate", "prisma", "typeorm"],
    "database design": ["database design", "database management", "dbms"],

    # ---------------- DevOps, cloud, systems, networking ----------------
    "git": ["git"],
    "github": ["github"],
    "gitlab": ["gitlab"],
    "bitbucket": ["bitbucket"],
    "version control": ["version control", "svn", "subversion", "mercurial"],
    "docker": ["docker"],
    "kubernetes": ["kubernetes", "k8s"],
    "aws": ["aws", "amazon web services"],
    "azure": ["azure"],
    "gcp": ["gcp", "google cloud"],
    "cloud computing": ["cloud computing"],
    "heroku": ["heroku"],
    "vercel": ["vercel", "netlify"],
    "linux": ["linux"],
    "unix": ["unix"],
    "ci/cd": ["ci/cd", "cicd", "continuous integration", "continuous deployment", "continuous delivery"],
    "github actions": ["github actions"],
    "jenkins": ["jenkins"],
    "terraform": ["terraform"],
    "ansible": ["ansible"],
    "nginx": ["nginx"],
    "devops": ["devops"],
    "grafana": ["grafana"],
    "prometheus": ["prometheus"],
    "splunk": ["splunk"],
    "networking": ["tcp/ip", "dns", "vpn", "routing and switching", "network administration",
                   "computer networks", "computer networking"],
    "cisco": ["cisco", "ccna", "ccnp"],
    "virtualization": ["vmware", "virtualbox", "hyper-v", "virtualization"],
    "windows server": ["windows server", "active directory"],
    "system administration": ["system administration", "sysadmin", "system administrator"],
    "technical support": ["technical support", "tech support", "help desk", "helpdesk", "it support",
                          "troubleshooting"],

    # ---------------- Software engineering practice and testing ----------------
    "unit testing": ["unit testing", "unit tests", "pytest", "jest", "junit"],
    "selenium": ["selenium"],
    "cypress": ["cypress"],
    "playwright": ["playwright"],
    "test automation": ["test automation", "automation testing", "automated testing"],
    "manual testing": ["manual testing"],
    "software testing": ["software testing"],
    "qa": ["quality assurance", "qa testing"],
    "tdd": ["tdd", "test-driven development", "test driven development"],
    "postman": ["postman"],
    "jira": ["jira"],
    "confluence": ["confluence"],
    "trello": ["trello"],
    "asana": ["asana"],
    "agile": ["agile", "scrum"],
    "kanban": ["kanban"],
    "vs code": ["vs code", "visual studio code"],
    "intellij": ["intellij"],
    "pycharm": ["pycharm"],
    "jupyter": ["jupyter", "jupyter notebook", "google colab", "colab"],
    "design patterns": ["design patterns", "object-oriented programming", "object oriented programming", "oop"],
    "data structures": ["data structures", "algorithms"],
    "system design": ["system design", "software architecture"],

    # ---------------- Data, ML and AI ----------------
    "machine learning": ["machine learning", "ml"],
    "deep learning": ["deep learning"],
    "nlp": ["nlp", "natural language processing"],
    "computer vision": ["computer vision", "opencv"],
    "object detection": ["object detection", "image classification", "image segmentation"],
    "neural networks": ["neural networks", "neural network", "convolutional neural network"],
    "reinforcement learning": ["reinforcement learning"],
    "speech recognition": ["speech recognition", "text to speech", "speech to text"],
    "recommendation systems": ["recommendation system", "recommendation systems",
                               "recommender system", "recommender systems"],
    "generative ai": ["generative ai", "genai", "gen ai"],
    "llm": ["llm", "llms", "large language model", "large language models"],
    "prompt engineering": ["prompt engineering"],
    "langchain": ["langchain", "llamaindex"],
    "hugging face": ["hugging face", "huggingface"],
    "retrieval augmented generation": ["retrieval augmented generation", "retrieval-augmented generation"],
    "pandas": ["pandas"],
    "numpy": ["numpy"],
    "scipy": ["scipy"],
    "scikit-learn": ["scikit-learn", "sklearn"],
    "tensorflow": ["tensorflow"],
    "keras": ["keras"],
    "pytorch": ["pytorch"],
    "gradient boosting": ["xgboost", "lightgbm", "catboost", "gradient boosting"],
    "spacy": ["spacy"],
    "streamlit": ["streamlit"],
    "mlops": ["mlops", "mlflow", "kubeflow"],
    "feature engineering": ["feature engineering"],
    "data cleaning": ["data cleaning", "data cleansing", "data wrangling", "data preprocessing",
                      "data preparation"],
    "predictive modeling": ["predictive modeling", "predictive modelling", "predictive analytics"],
    "time series": ["time series"],
    "a/b testing": ["a/b testing", "ab testing", "a/b tests"],
    "statistics": ["statistics", "statistical analysis", "hypothesis testing"],
    "data analysis": ["data analysis", "data analytics"],
    "data science": ["data science"],
    "data mining": ["data mining"],
    "web scraping": ["web scraping", "beautifulsoup", "scrapy"],
    "matplotlib": ["matplotlib"],
    "seaborn": ["seaborn"],
    "plotly": ["plotly"],
    "data visualization": ["data visualization", "data visualisation", "dashboards"],
    "tableau": ["tableau"],
    "power bi": ["power bi", "powerbi"],
    "looker": ["looker", "looker studio", "data studio"],
    "qlik": ["qlik", "qlikview", "qlik sense"],
    "power query": ["power query", "dax"],
    "business intelligence": ["business intelligence"],
    "google sheets": ["google sheets"],
    "pivot tables": ["pivot table", "pivot tables", "vlookup", "xlookup"],
    "spss": ["spss"],
    "stata": ["stata"],
    "etl": ["etl", "data pipeline", "data pipelines"],
    "data engineering": ["data engineering"],
    "data modeling": ["data modeling", "data modelling", "star schema"],
    "data warehousing": ["data warehouse", "data warehousing", "data warehouses"],
    "big data": ["big data", "hadoop", "mapreduce"],
    "apache spark": ["apache spark", "pyspark", "spark sql"],
    "kafka": ["kafka", "apache kafka"],
    "airflow": ["airflow", "apache airflow"],
    "dbt": ["dbt"],
    "bigquery": ["bigquery"],
    "redshift": ["redshift"],
    "databricks": ["databricks"],

    # ---------------- Mobile, embedded, games, blockchain ----------------
    "android": ["android", "android development", "android studio"],
    "ios": ["ios", "ios development", "xcode"],
    "swift": ["swiftui"],
    "flutter": ["flutter"],
    "react native": ["react native"],
    "mobile development": ["mobile app development", "mobile development", "mobile application development"],
    "embedded systems": ["embedded systems", "embedded c", "arduino", "raspberry pi", "microcontroller",
                         "microcontrollers", "stm32"],
    "iot": ["iot", "internet of things"],
    "vhdl": ["vhdl", "verilog", "fpga"],
    "unreal engine": ["unreal engine"],
    "unity": ["unity 3d", "unity3d", "unity engine"],
    "game development": ["game development", "game design"],
    "blockchain": ["blockchain", "smart contracts", "web3", "ethereum"],

    # ---------------- Cybersecurity ----------------
    "cybersecurity": ["cybersecurity", "cyber security", "information security", "infosec"],
    "penetration testing": ["penetration testing", "pen testing", "ethical hacking", "vulnerability assessment",
                            "owasp", "burp suite", "metasploit", "kali linux", "nmap", "wireshark"],
    "incident response": ["incident response", "threat detection", "threat hunting", "siem"],
    "encryption": ["encryption", "cryptography"],
    "firewall": ["firewall", "firewalls"],
    "identity and access management": ["identity and access management"],
    "security compliance": ["iso 27001", "soc 2", "gdpr", "hipaa", "pci dss"],

    # ---------------- Design, UX, media ----------------
    "figma": ["figma"],
    "adobe xd": ["adobe xd"],
    "photoshop": ["photoshop", "adobe photoshop"],
    "illustrator": ["adobe illustrator"],
    "indesign": ["indesign"],
    "after effects": ["after effects"],
    "premiere pro": ["premiere pro", "adobe premiere"],
    "lightroom": ["lightroom"],
    "canva": ["canva"],
    "coreldraw": ["coreldraw"],
    "adobe creative suite": ["adobe creative suite", "adobe creative cloud"],
    "ui design": ["ui design", "ui/ux", "ui ux", "user interface design"],
    "ux design": ["ux design", "user experience design", "ux research"],
    "wireframing": ["wireframe", "wireframes", "wireframing"],
    "prototyping": ["prototyping"],
    "user research": ["user research", "usability testing", "user testing"],
    "design systems": ["design system", "design systems"],
    "graphic design": ["graphic design"],
    "typography": ["typography"],
    "branding": ["branding", "brand identity"],
    "motion graphics": ["motion graphics", "motion design"],
    "video editing": ["video editing", "final cut pro", "davinci resolve"],
    "3d modeling": ["3d modeling", "3d modelling", "blender", "3ds max"],
    "autocad": ["autocad"],
    "solidworks": ["solidworks"],
    "revit": ["revit"],
    "ansys": ["ansys"],
    "cad design": ["cad design", "computer-aided design", "computer aided design"],
    "photography": ["photography", "photo editing"],

    # ---------------- Marketing and content ----------------
    "digital marketing": ["digital marketing"],
    "seo": ["seo", "search engine optimization", "search engine optimisation"],
    "search engine marketing": ["search engine marketing"],
    "ppc": ["ppc", "pay per click", "pay-per-click"],
    "google analytics": ["google analytics", "ga4"],
    "google ads": ["google ads", "adwords", "google adwords"],
    "facebook ads": ["facebook ads", "meta ads", "meta business suite"],
    "social media marketing": ["social media marketing", "social media management", "social media strategy"],
    "content marketing": ["content marketing", "content strategy"],
    "email marketing": ["email marketing", "email campaigns"],
    "marketing automation": ["marketing automation", "marketo", "pardot"],
    "hubspot": ["hubspot"],
    "mailchimp": ["mailchimp"],
    "copywriting": ["copywriting", "copywriter"],
    "content writing": ["content writing", "blog writing"],
    "technical writing": ["technical writing", "documentation writing"],
    "keyword research": ["keyword research", "semrush", "ahrefs"],
    "search console": ["search console"],
    "market research": ["market research", "competitor analysis", "competitive analysis"],
    "brand management": ["brand management", "brand strategy"],
    "affiliate marketing": ["affiliate marketing"],
    "influencer marketing": ["influencer marketing"],
    "lead generation": ["lead generation"],
    "conversion optimization": ["conversion rate optimization", "conversion optimization"],
    "e-commerce": ["e-commerce", "ecommerce"],
    "public relations": ["public relations", "media relations", "press releases"],
    "event management": ["event management", "event planning"],

    # ---------------- Sales and customer support ----------------
    "sales": ["sales", "b2b sales", "b2c sales", "inside sales"],
    "business development": ["business development"],
    "account management": ["account management", "key account"],
    "customer service": ["customer service", "customer support", "customer success", "customer care",
                         "client relations"],
    "negotiation": ["negotiation", "negotiating"],
    "cold calling": ["cold calling", "cold calls", "cold outreach"],
    "crm": ["crm", "customer relationship management"],
    "salesforce": ["salesforce"],
    "zoho": ["zoho"],
    "zendesk": ["zendesk", "freshdesk", "intercom"],
    "call center": ["call center", "call centre", "bpo"],

    # ---------------- Finance and accounting ----------------
    "accounting": ["accounting"],
    "bookkeeping": ["bookkeeping"],
    "financial analysis": ["financial analysis", "financial reporting", "financial statements"],
    "financial modeling": ["financial modeling", "financial modelling", "dcf"],
    "budgeting": ["budgeting", "budget management"],
    "forecasting": ["forecasting", "forecasts"],
    "quickbooks": ["quickbooks"],
    "tally": ["tally erp", "tallyprime"],
    "sap": ["sap erp", "sap fico", "sap hana"],
    "erp": ["erp"],
    "gst": ["gst", "goods and services tax"],
    "taxation": ["taxation", "tax preparation", "income tax", "tax compliance"],
    "auditing": ["auditing", "internal audit", "audit"],
    "accounts payable": ["accounts payable"],
    "accounts receivable": ["accounts receivable"],
    "reconciliation": ["reconciliation", "bank reconciliation"],
    "valuation": ["valuation", "equity research"],
    "ifrs": ["ifrs", "gaap"],
    "payroll": ["payroll"],
    "bloomberg": ["bloomberg", "bloomberg terminal"],
    "mergers and acquisitions": ["mergers and acquisitions", "m&a"],
    "risk management": ["risk management", "risk assessment"],
    "compliance": ["compliance", "regulatory compliance", "aml", "kyc"],

    # ---------------- HR and people ----------------
    "recruitment": ["recruitment", "recruiting", "talent acquisition", "headhunting"],
    "candidate sourcing": ["candidate sourcing", "sourcing candidates", "boolean search"],
    "interviewing": ["interviewing", "conducting interviews", "screening candidates"],
    "onboarding": ["onboarding", "employee onboarding"],
    "employee engagement": ["employee engagement", "employee relations"],
    "hris": ["hris", "workday", "bamboohr"],
    "performance management": ["performance management", "performance appraisal", "performance reviews"],
    "training and development": ["training and development", "learning and development", "l&d"],
    "hr operations": ["hr policies", "hr operations", "human resources"],
    "labour law": ["labour law", "labor law", "employment law"],
    "compensation and benefits": ["compensation and benefits"],

    # ---------------- Management and operations ----------------
    "project management": ["project management", "project planning", "pmp", "prince2"],
    "product management": ["product management", "product roadmap", "roadmapping"],
    "stakeholder management": ["stakeholder management", "stakeholder communication"],
    "business analysis": ["business analysis", "requirements gathering", "requirement gathering",
                          "user stories", "business requirements"],
    "operations management": ["operations management", "process improvement"],
    "six sigma": ["six sigma", "lean six sigma", "kaizen"],
    "change management": ["change management"],
    "quality control": ["quality control", "iso 9001"],
    "supply chain": ["supply chain", "supply chain management"],
    "logistics": ["logistics"],
    "inventory management": ["inventory management", "stock management"],
    "procurement": ["procurement", "purchasing", "vendor management"],
    "okrs": ["okr", "okrs"],
    "kpi": ["kpi", "kpis", "key performance indicators"],

    # ---------------- Office and administration ----------------
    "microsoft office": ["microsoft office", "ms office", "office 365", "microsoft 365"],
    "excel": ["microsoft excel", "ms excel", "advanced excel"],
    "microsoft word": ["microsoft word", "ms word"],
    "powerpoint": ["powerpoint", "ms powerpoint", "google slides"],
    "google workspace": ["google workspace", "g suite", "google docs"],
    "data entry": ["data entry"],
    "calendar management": ["calendar management"],

    # ---------------- Language, education, research ----------------
    "translation": ["translation", "localization", "localisation", "interpretation", "subtitling"],
    "transcription": ["transcription", "transcribing"],
    "proofreading": ["proofreading", "copy editing", "copyediting"],
    "data annotation": ["data annotation", "data labeling", "data labelling", "annotation"],
    "content moderation": ["content moderation"],
    "teaching": ["teaching", "tutoring", "curriculum development", "lesson planning"],
    "research": ["academic research", "literature review", "research methodology"],

    # ---------------- Healthcare, legal, engineering ----------------
    "patient care": ["patient care", "patient assessment"],
    "electronic health records": ["ehr", "emr", "electronic health records"],
    "legal research": ["legal research", "legal drafting"],
    "contract management": ["contract drafting", "contract review", "contract management"],
    "litigation": ["litigation"],
    "intellectual property": ["intellectual property", "trademark"],
    "scada": ["scada"],
    "circuit design": ["circuit design", "pcb design", "altium"],
    "primavera": ["primavera"],
}

# Aliases that are also ordinary English words or very short. Matched only with this exact casing.
# Aliases of 2 characters or fewer (R, Go) are also rejected when followed by "-" (R-squared, Go-to-market).
CASE_SENSITIVE_SKILLS = {
    "react": ["React"],
    "express": ["Express"],
    "excel": ["Excel"],
    "r": ["R"],
    "golang": ["Go", "Golang"],
    "swift": ["Swift"],
    "rust": ["Rust"],
    "notion": ["Notion"],
    "slack": ["Slack"],
    "snowflake": ["Snowflake"],
    "sketch": ["Sketch"],
    "unity": ["Unity"],
    "illustrator": ["Illustrator"],
    "apache spark": ["Spark"],
    "bert": ["BERT"],
    "retrieval augmented generation": ["RAG"],
    "sas": ["SAS"],
    "sap": ["SAP"],
    "tally": ["Tally"],
    "plc": ["PLC"],
    "bim": ["BIM"],
    "identity and access management": ["IAM"],
}

SOFT_SKILLS = {
    "communication": ["communication skills", "communication", "written communication", "verbal communication"],
    "leadership": ["leadership", "team leadership", "team lead"],
    "teamwork": ["teamwork", "team player", "collaboration", "collaborative"],
    "problem solving": ["problem solving", "problem-solving", "analytical skills", "analytical thinking",
                        "critical thinking"],
    "time management": ["time management", "prioritization"],
    "presentation skills": ["presentation skills", "public speaking", "presentations"],
    "adaptability": ["adaptability", "flexibility"],
    "creativity": ["creativity", "creative thinking"],
    "attention to detail": ["attention to detail", "detail-oriented", "detail oriented"],
    "mentoring": ["mentoring", "coaching"],
}


def _compile(alias: str, ignore_case: bool = True) -> re.Pattern:
    """Whole-word pattern for one alias.

    Spaces in the alias match any whitespace, including line breaks, because PDF text wraps lines.
    The surrounding checks stop "java" matching inside "javascript" and "js" inside "node.js".
    """
    body = r"\s+".join(re.escape(word) for word in alias.split())
    if ignore_case:
        return re.compile(r"(?<![\w+#.])" + body + r"(?![\w+#])", re.IGNORECASE)
    after = r"(?![\w+#&-])" if len(alias) <= 2 else r"(?![\w+#&])"
    return re.compile(r"(?<![\w+#.&])" + body + after)


def _build_patterns() -> dict:
    groups = dict(SKILLS)
    if INCLUDE_SOFT_SKILLS:
        groups.update(SOFT_SKILLS)
    patterns = {skill: [_compile(a) for a in aliases] for skill, aliases in groups.items()}
    for skill, aliases in CASE_SENSITIVE_SKILLS.items():
        patterns.setdefault(skill, []).extend(_compile(a, ignore_case=False) for a in aliases)
    return patterns


_PATTERNS = _build_patterns()


def skill_count() -> int:
    """Number of distinct skills the tool recognizes."""
    return len(_PATTERNS)


def extract_skills(text: str) -> set[str]:
    """Return the set of canonical skills mentioned in the text."""
    return {
        skill
        for skill, patterns in _PATTERNS.items()
        if any(p.search(text) for p in patterns)
    }


def parse_custom_skills(raw: str) -> list[str]:
    """'Bootstrap, Figma; SEO' -> ['bootstrap', 'figma', 'seo'] (deduplicated, max 30)."""
    seen, out = set(), []
    for part in re.split(r"[,;\n]", raw or ""):
        skill = " ".join(part.lower().split())
        if skill and len(skill) <= 40 and skill not in seen:
            seen.add(skill)
            out.append(skill)
    return out[:30]


def find_custom_skills(skills: list[str], text: str) -> set[str]:
    """Return which of the user-supplied skills appear in the text."""
    return {s for s in skills if _compile(s).search(text)}