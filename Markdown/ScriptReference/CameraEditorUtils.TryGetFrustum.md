---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CameraEditorUtils.TryGetFrustum.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CameraEditorUtils.TryGetFrustum.html"
source_sha256: d94ec4ff71affd55420cbbd5f0ce97fd8755fe7c7f3f68d0870fc878e4b7011c
---

# [CameraEditorUtils](CameraEditorUtils.md).TryGetFrustum

## Declaration

```csharp
public static bool TryGetFrustum(Camera camera,
Vector3[] near,
Vector3[] far,
out float frustumAspect);
```

### Parameters

| Parameter | Description |
| --- | --- |
| camera | Camera to use. |
| near | The corners of the near plane. (A minimum size of 4 elements is required.) |
| far | The corners of the far plane. (A minimum size of 4 elements is required.) |
| frustumAspect | The aspect ratio of the frustrum. |

### Returns

**bool**
Whether the frustrum was calculated.

### Description

Calculate the frustrum corners.  
  
Corners are calculated in this order: left bottom, left top, right top, right bottom.
