# Group 28 – GitHub team instructions

1. Repository owner creates the repo and pushes the agreed starter version.
2. Invite the other three members as collaborators.
3. Each teammate clones the repository and creates a feature branch:
```bash
git clone <repository-url>
cd group28-irrigation-assistant
git checkout -b feature/<module-name>
```
4. Edit only the assigned files, run tests, then:
```bash
git add <your-files>
git commit -m "Implement <specific feature>"
git push -u origin feature/<module-name>
```
5. Open a Pull Request. Repository owner reviews and merges it after tests pass.

## Suggested ownership
- Parvadhavarthni: intent detection and entity extraction.
- Gautham: dialogue manager and integration.
- Puja Sai: irrigation engine and synthetic data.
- Visali: Streamlit interface, tests and screenshots.

Keep individual commits/PRs as contribution evidence. Do not share passwords or commit using another member's account. Avoid simultaneous edits to the same file.

## Final release
```bash
git checkout main
git pull
pytest -q
streamlit run app.py
git tag assignment-1
git push origin assignment-1
```
Only tag the final tested Phase I version.
