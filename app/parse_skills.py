from pathlib import Path
import frontmatter

SKILL_BASE_FOLDER = Path(__file__).cwd() / ".claude" / "skills"

def parse_skills_frontmatter() : 
    if not SKILL_BASE_FOLDER.is_dir():
        return ""
    skills = []
    for item in SKILL_BASE_FOLDER.iterdir() : 
        if not item.is_dir() or item.name.startswith("."):
            continue
        skill_file = item / "SKILL.md"
        if not skill_file.is_file():
            continue
        skill = frontmatter.load(skill_file)
        skill_name = skill.metadata.get("name", item.name)
        skill_description = skill.metadata.get("description","No description provided")
        skills.append(f"- {skill_name}: {skill_description}")
    return "".join(skills)

def get_skill_body(skill_name) :
    skill_file = SKILL_BASE_FOLDER / skill_name / "SKILL.md"
    if not skill_file.is_file():
        return "SKILL not found"
    skill = frontmatter.load(skill_file)
    return skill.content
