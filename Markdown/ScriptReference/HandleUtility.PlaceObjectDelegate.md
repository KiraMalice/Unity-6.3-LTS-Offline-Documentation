---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.PlaceObjectDelegate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.PlaceObjectDelegate.html"
source_sha256: d243533e42f39aa3df9c042b3f5cdf7944477ffa3bc52c2f2b0271a4ad37970e
---

# [HandleUtility](HandleUtility.md).PlaceObjectDelegate

## Declaration

```csharp
public delegate bool PlaceObjectDelegate(Vector2 guiPosition,
out Vector3 position,
out Vector3 normal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| guiPosition | The GUI position in the [SceneView](SceneView.md). You can pass Event.current.mousePosition to this parameter in most cases. |
| position | Returns the nearest intersected point to a ray cast from the [guiPosition](HandleUtility-guiPosition.md) into the scene. |
| normal | Returns the normal of the nearest intersected point to a ray cast from the mouse position into the scene. |

### Description

This is the method definition for [placeObjectCustomPasses](HandleUtility-placeObjectCustomPasses.md).
