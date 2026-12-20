---
title: "Plugins and distribution"
description: "A plugin is how a skill or a tool is packaged and handed to someone else."
---

!!! abstract "You can explain"

    A plugin is how a skill or a tool is packaged and handed to someone else.

## See it

A skill folder on your machine is not yet something another person can install. A plugin is that package: the skill, or an MCP server, plus the metadata an installer needs.

Anthropic's desktop-extensions note describes one-click installation of an MCP server into Claude Desktop. The click is the distribution step. What gets installed is still a server that can expose tools. The installer has decided to trust the package.

## Three moves

1. **Package.** Put the skill or the server, its version, and its permissions in one artefact. A folder with no version is not something you can roll back.
2. **Say what it can touch.** The install prompt should name the tools and the data, not only the product name.
3. **Pin it.** Record the version you installed. An update is a new decision, because the new version can add a tool the old one did not have.

!!! warning "Where it breaks"

    One-click install is a short path to a server you have not read. The convenience is the risk.

    An unversioned package cannot be rolled back to the build you tested.

!!! example "Your turn"

    A plugin update adds a tool that can send mail. The old version could only read a calendar.

!!! question "Check yourself"

    What has to happen before the update is installed for the whole company?

??? success "Answers"

    Someone reads the new tool, decides who may use it, and installs the new version on purpose. A silent update would hand every existing user a send-mail tool they did not accept.

## Go further

- [Anthropic, Desktop Extensions](https://www.anthropic.com/research/desktop-extensions)
- [Agent skills](agent-skills.md)
