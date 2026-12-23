---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.Stage.OnCloseStage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.Stage.OnCloseStage.html"
source_sha256: 50f404ebaa8b6cb9665d3883c1eb091b59e907cd5d776f6aafb88066918ab400
---

# [Stage](SceneManagement.Stage.md).OnCloseStage

## Declaration

```csharp
protected void OnCloseStage();
```

### Description

Unity calls this method when the Stage is closed. Classes that inherit from Stage should implement cleanup logic in this method.

A Stage can remain open even after another Stage becomes the active Stage. Unity only closes a Stage once it's no longer visible in the Scene view breadcrumb bar. OnOpenStage and OnCloseStage is only called once each.
