# AI Workflows Academy: free templates

Every template from the [AI Workflows Academy](https://www.youtube.com/@aiworkflowsacademy) YouTube channel,
free, with no sign-up. Each workflow is written once with AI and then runs every week with no AI and $0 after setup.

| Video | Make your own copy | Files |
| --- | --- | --- |
| One Click PowerPoint Deck | [aiworkflowsacademy.vercel.app/deck](https://aiworkflowsacademy.vercel.app/deck) | [templates/one-click-powerpoint-deck](templates/one-click-powerpoint-deck) |

All companies and data in these templates are made up.

## How this repo is laid out

- `templates/<video>/`: the script files, prompts and sample data for each video.
- `site/`: the small resources site at aiworkflowsacademy.vercel.app (plain HTML, no build step).
- `tools/build_site.py`: regenerates each video's page and zip from `templates/`.

The site counts page visits with Vercel Web Analytics: no cookies, no names or emails, no forms.

## License

MIT. Use the templates, change them and share them freely. See [LICENSE](LICENSE).
