---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneView.Frame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneView.Frame.html"
source_sha256: 7ee8b7de2fe3dba1df9de1e977c4415c0b695c511627562dc59f0ec848344f48
---

# [SceneView](SceneView.md).Frame

## Declaration

```csharp
public bool Frame(Bounds bounds,
bool instant);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bounds | The bounds to frame in the Scene view. |
| instant | Set to true to immediately frame the camera. Set to false to animate the action. |

### Returns

**bool**
Returns true if the given bounds can be encompassed in the Scene view. Returns false otherwise.

### Description

Frames the given bounds in the Scene view.
