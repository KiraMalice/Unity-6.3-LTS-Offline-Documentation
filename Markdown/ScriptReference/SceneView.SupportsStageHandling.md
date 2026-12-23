---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneView.SupportsStageHandling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneView.SupportsStageHandling.html"
source_sha256: 08e3a2a5eca9e8f136051050bc9eb775689527731e233013763c24a94f3caa63
---

# [SceneView](SceneView.md).SupportsStageHandling

## Declaration

```csharp
protected bool SupportsStageHandling();
```

### Returns

**bool**
True if the Scene view automatically reacts to stage changes.

### Description

Override this method to control whether the Scene view should change when you switch from one stage to another stage.

By default, the Scene view changes when you switch from one stage to another. For example, the Scene view changes to render the Prefab Stage when you open that stage.
