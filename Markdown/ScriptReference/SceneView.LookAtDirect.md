---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneView.LookAtDirect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneView.LookAtDirect.html"
source_sha256: 5c9462c59c2d136111c9ccf2928358400bfe64de4bf7c2286d6e22cf4a856483
---

# [SceneView](SceneView.md).LookAtDirect

## Declaration

```csharp
public void LookAtDirect(Vector3 point,
Quaternion direction);
```

## Declaration

```csharp
public void LookAtDirect(Vector3 point,
Quaternion direction,
float newSize);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | The position in world space to frame. |
| direction | The direction from which the Scene view should view the point. |
| newSize | The amount of camera zoom. Sets [size](SceneView-size.md). |

### Description

[LookAt](SceneView.LookAt.md) without animating the scene movement.
