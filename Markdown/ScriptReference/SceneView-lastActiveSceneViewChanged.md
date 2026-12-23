---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneView-lastActiveSceneViewChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneView-lastActiveSceneViewChanged.html"
source_sha256: 36e5e89a114bd22545addf747b0d68efd41eb40a143df066ab52bb036a940511
---

# [SceneView](SceneView.md).lastActiveSceneViewChanged

## Declaration

```csharp
public static Action<SceneView,SceneView> lastActiveSceneViewChanged;
```

### Description

Register to this callback to get notified when the active Scene View changes.

The callback will be called with a reference to the previously active Scene View and the newly active Scene View.
