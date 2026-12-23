---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.PreviewSceneStage.OnCloseStage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.PreviewSceneStage.OnCloseStage.html"
source_sha256: 331719648804090e48cfbdc34a551b49ead32f02bb80a6910c98c8146e371016
---

# [PreviewSceneStage](SceneManagement.PreviewSceneStage.md).OnCloseStage

## Declaration

```csharp
protected void OnCloseStage();
```

### Description

Unity calls this method when the Stage is closed. Classes that inherit from PreviewSceneStage should implement cleanup logic in this method.

A Stage can remain open even after another Stage becomes the active Stage. Unity only closes a Stage once it's no longer visible in the Scene view breadcrumb bar. OnOpenStage and OnCloseStage is only called once each.  
  
If you override this method, call the base method base.OnCloseStage() from within the implementation to unload the preview Scene associated with the stage. [PreviewSceneStage.scene](SceneManagement.PreviewSceneStage-scene.md) will be invalid after that point.
