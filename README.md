# Felix Experiences website

Small-group empanada and mate workshops in Caballito, Buenos Aires.

## What is in here
- `content_en.py`: every word on the English site. A Hebrew file (`content_he.py`) will sit next to it.
- `site.css`: colours, fonts and layout.
- `site.js`: animations, flip cards, the empanada fold and the booking form.
- `mate3d.js`: the 3D mate cup (turns slowly, follows the mouse, spins with a finger).
- `build.py`: turns the files above into the finished website (the `site` folder).
- `netlify.toml`: tells Netlify how to build it.

## How changes go live
Netlify watches this repository. Every change on the `main` branch is published automatically.
Changes on any other branch get their own preview link first, so they can be checked on a laptop and a phone before going live.

## Settings
- Contact email shown on the site: set `FELIX_EMAIL` in Netlify (Site configuration → Environment variables). Leave it empty to hide the email.
- Booking requests arrive through Netlify Forms (form name: `booking`).

- 16 Dec 2026: logo intro on the Felix Experiences home pages (once per visit, tap to skip).
