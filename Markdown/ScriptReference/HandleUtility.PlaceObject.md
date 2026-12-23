---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.PlaceObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.PlaceObject.html"
source_sha256: 75083a991fbf649087f828e6d04fd321426be2576876981101d3f6438f322081
---

# [HandleUtility](HandleUtility.md).PlaceObject

## Declaration

```csharp
public static bool PlaceObject(Vector2 guiPosition,
out Vector3 position,
out Vector3 normal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| guiPosition | The GUI position in the [SceneView](SceneView.md). You can pass Event.current.mousePosition to this parameter in most cases. |
| position | Returns the nearest intersected point to a ray cast from the mouse position into the scene. |
| normal | Returns the normal of the nearest intersected point to a ray cast from the mouse position into the scene. |

### Returns

**bool**
Returns true if the raycast intersected something in the scene; otherwise, false.

### Description

Casts a ray against the loaded scenes and returns the nearest intersected point on a collider.

Use this method to match the behavior of drag and drop in the [SceneView](SceneView.md).  
  
[PlaceObject](HandleUtility.PlaceObject.md) also queries any delegates registered to [placeObjectCustomPasses](HandleUtility-placeObjectCustomPasses.md) when determining the nearest point.
