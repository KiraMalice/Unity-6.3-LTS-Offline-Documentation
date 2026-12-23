---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.Stage.OnOpenStage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.Stage.OnOpenStage.html"
source_sha256: 471c58f0ff5770f7cafdaec2d431ca93b89a59b587e57138a234492f0d8819b4
---

# [Stage](SceneManagement.Stage.md).OnOpenStage

## Declaration

```csharp
protected bool OnOpenStage();
```

### Returns

**bool**
`true` if Unity opened the Stage successfully, otherwise returns `false`.

### Description

Unity calls this method when the Stage is opened. Classes that inherit from Stage should implement initialization logic in this method.

A Stage can remain open even after another Stage becomes the active Stage. Unity only closes a Stage once it's no longer visible in the Scene view breadcrumb bar. OnOpenStage and OnCloseStage is only called once each.
