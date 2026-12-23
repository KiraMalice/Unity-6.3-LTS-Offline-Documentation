---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.CalculateObliqueMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.CalculateObliqueMatrix.html"
source_sha256: f677015fad3896a84eeee30ba18b829074b10f1042fff3527eec4b293f2c44bb
---

# [Camera](Camera.md).CalculateObliqueMatrix

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Matrix4x4 CalculateObliqueMatrix(Vector4 clipPlane);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clipPlane | Vector4 that describes a clip plane. |

### Returns

**Matrix4x4**
Oblique near-plane projection matrix.

### Description

Calculates and returns oblique near-plane projection matrix.

Given a clip plane vector, this function returns camera's projection matrix which has this clip plane set as its near plane.
