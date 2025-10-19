# -*- coding: utf-8 -*-
# Copyright (c) 2024 Manuel Schneider

import json
from pathlib import Path

from albert import *

md_iid = "3.0"
md_version = "2.0"
md_name = "Positron Projects"
md_description = "Open Positron projects via Project Manager Extension"
md_license = "MIT"
md_url = "https://github.com/AlbertRapp/albert-launcher-positron-extension"
md_authors = "@albertrapp"


class Plugin(PluginInstance, TriggerQueryHandler):
    def __init__(self):
        PluginInstance.__init__(self)
        TriggerQueryHandler.__init__(self)

    def defaultTrigger(self):
        return "pos "

    def load_projects(self):
        all_projects = []

        # Possible base paths for Project Manager storage
        base_paths = [
            Path.home()
            / ".positron"
            / "User"
            / "globalStorage"
            / "alefragnani.project-manager",
            Path.home()
            / ".config"
            / "Positron"
            / "User"
            / "globalStorage"
            / "alefragnani.project-manager",
        ]

        # Also check extension folders
        extension_paths = list(
            Path.home().glob(".positron/extensions/alefragnani.project-manager-*")
        )
        base_paths.extend(extension_paths)

        for base_path in base_paths:
            if not base_path.exists():
                continue

            # Load manually created projects
            projects_file = base_path / "projects.json"
            if projects_file.exists():
                try:
                    with open(projects_file) as f:
                        manual_projects = json.load(f)
                        for project in manual_projects:
                            project["source"] = "manual"
                        all_projects.extend(manual_projects)
                except:
                    pass

            # Load git-backed projects
            git_projects_file = base_path / "projects_cache_git.json"
            if git_projects_file.exists():
                try:
                    with open(git_projects_file) as f:
                        git_projects = json.load(f)
                        for project in git_projects:
                            project["source"] = "git"
                        all_projects.extend(git_projects)
                except:
                    pass

        return all_projects

    def handleTriggerQuery(self, query):
        stripped = query.string.strip().lower()
        results = []
        projects = self.load_projects()

        if not projects:
            query.add(
                StandardItem(
                    id=self.id(),
                    text="No projects found",
                    subtext="Check if Project Manager extension is installed and has projects",
                )
            )
            return

        for project in projects:
            name = project.get("name", "")
            path = project.get("fullPath", "")
            if path == "":
                path = project.get("rootPath", "")
            source = project.get("source", "unknown")

            if not stripped or stripped in name.lower():
                results.append(
                    StandardItem(
                        id=self.id(),
                        text=name,
                        subtext=f"{path} ({source})",
                        actions=[
                            Action(
                                "open",
                                "Open in Positron",
                                lambda project_path=path: runDetachedProcess(
                                    ["positron", project_path]
                                ),
                            )
                        ],
                    )
                )

        if results:
            query.add(results)
        else:
            query.add(
                StandardItem(
                    id=self.id(),
                    text=f"No projects match '{query.string}'",
                    subtext="Try a different search term",
                )
            )
