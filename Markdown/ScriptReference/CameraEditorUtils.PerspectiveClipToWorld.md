---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CameraEditorUtils.PerspectiveClipToWorld.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CameraEditorUtils.PerspectiveClipToWorld.html"
source_sha256: 35069a8a7897da2210e25ade76bc763395f0077cf10e3fb5e44730837a6118a8
---

# [CameraEditorUtils](CameraEditorUtils.md).PerspectiveClipToWorld

## Declaration

```csharp
public static Vector3 PerspectiveClipToWorld(Matrix4x4 clipToWorld,
Vector3 viewPositionWS,
Vector3 positionCS);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clipToWorld | Clip to world matrix to use. |
| viewPositionWS | The viewer's position in world space. |
| positionCS | The position in clip space. |

### Returns

**Vector3**
The corresponding world space position.

### Description

Calculate the world space position of a point in clip space.  
  
The z component will be used to get the point at the distance z from the viewer.
