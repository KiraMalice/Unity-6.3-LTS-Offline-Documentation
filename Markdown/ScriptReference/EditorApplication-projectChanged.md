---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication-projectChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication-projectChanged.html"
source_sha256: 48725030b2d6cf8acc52b7c8905a7f88cf1caa94f5aa4a24d6fc37a32b0c76e8
---

# [EditorApplication](EditorApplication.md).projectChanged

## Declaration

```csharp

```

### Description

Event that is raised whenever the state of the project changes.

Actions that trigger this event include creating, renaming, or reparenting assets, as well as moving or renaming folders in the project. Note that the event is not raised immediately in response to these actions, but rather during the next update of the editor application.  
  
Actions taken with assets that have [HideFlags.HideInHierarchy](HideFlags.HideInHierarchy.md) set will not cause this event to be raised.  
  
Additional resources: [EditorWindow.OnProjectChange](EditorWindow.OnProjectChange.md).
