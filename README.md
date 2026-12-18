# PR Shark site

Support, privacy and terms pages for the PR Shark iPhone app, served by GitHub Pages at https://prshark.github.io/prshark-site/.

- Edit the page text in `src/*.html` (body only; `{{EMAIL}}` is the contact address).
- Rebuild: `python3 build.py <support email>`, then commit the generated `index.html` files and push to `main`.
- The app links to `/privacy/` and `/terms/` (`PRShark/App/AppLinks.swift` in fhaqqi/pr-shark), and App Store Connect uses `/support/` and `/privacy/`. Keep those paths.
