---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorController.AddLayer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorController.AddLayer.html"
source_sha256: 6a131a44d1dd7c1e848790b2da4aabb10e8be405ee7ec609cc2cf5e1a1bbc9ca
---

# [AnimatorController](Animations.AnimatorController.md).AddLayer

## Declaration

```csharp
public void AddLayer(string name);
```

## Declaration

```csharp
public void AddLayer(Animations.AnimatorControllerLayer layer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the Layer. |
| layer | The layer to add. |

### Description

Utility function to add a layer to the controller.

This function pushes an Undo operation.
