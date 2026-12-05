name: "Pull Request"
description: "Submit code, docs, or translations"
title: ""
body:
  - type: markdown
    attributes:
      value: "Thanks for contributing! ☕ Quick checklist before you submit."
  - type: checkboxes
    id: checks
    attributes:
      label: "Checklist"
      options:
        - label: "Tested — all affected tools still work (paste output below)"
          required: true
        - label: "No new PyPI deps for core search (yt-dlp exception for video only)"
        - label: "Type hints on new functions"
        - label: "README updated if user-facing change"
  - type: textarea
    id: what
    attributes:
      label: "What does this change?"
    validations:
      required: true
  - type: textarea
    id: why
    attributes:
      label: "Why?"
    validations:
      required: true
  - type: textarea
    id: tests
    attributes:
      label: "Test results (paste output)"
      render: shell
    validations:
      required: true
