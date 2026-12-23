---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.Stage.OnReturnToStage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.Stage.OnReturnToStage.html"
source_sha256: 11a2a0cb8e2c5ee24fe00ac5cd307bd7ad6759dabc88f5210484a1c46d6d61cd
---

# [Stage](SceneManagement.Stage.md).OnReturnToStage

## Declaration

```csharp
protected void OnReturnToStage();
```

### Description

Unity calls this method when you return to a Stage that is already open.

A Stage can remain open even after another Stage becomes the active Stage. Unity only closes a Stage once it's no longer visible in the Scene view breadcrumb bar. OnReturnToStage is called when clicking the breadcrumb of a stage that is not the current one.
