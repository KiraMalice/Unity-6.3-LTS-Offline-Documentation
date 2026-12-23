---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.PreviewSceneStage.OnOpenStage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.PreviewSceneStage.OnOpenStage.html"
source_sha256: ac7f3f49d9c8be6a1736ff853698db7a9f6c82cbf428667e5b2ddeb8715d9205
---

# [PreviewSceneStage](SceneManagement.PreviewSceneStage.md).OnOpenStage

## Declaration

```csharp
protected bool OnOpenStage();
```

### Returns

**bool**
If your Stage opened successfully return `true`, otherwise return `false`.

### Description

Unity calls this method when the Stage is opened. Classes that inherit from PreviewSceneStage should implement initialization logic in this method.

A Stage can remain open even after another Stage becomes the active Stage. Unity only closes a Stage once it's no longer visible in the Scene view breadcrumb bar. OnOpenStage and OnCloseStage is only called once each.  
  
If you override this method, call the base method base.OnOpenStage() from within the implementation to load the preview Scene associated with the stage. [PreviewSceneStage.scene](SceneManagement.PreviewSceneStage-scene.md) will be valid after that point.
