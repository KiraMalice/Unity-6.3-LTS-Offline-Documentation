---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Matrix4x4.LookAt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Matrix4x4.LookAt.html"
source_sha256: 1f29715976e471de26e2854cf2717cc55e22abbc10f711a2dc3d0ebc7754ae87
---

# [Matrix4x4](Matrix4x4.md).LookAt

## Declaration

```csharp
public static Matrix4x4 LookAt(Vector3 from,
Vector3 to,
Vector3 up);
```

### Parameters

| Parameter | Description |
| --- | --- |
| from | The source point. |
| to | The target point. |
| up | The vector describing the up direction (typically [Vector3.up](Vector3-up.md)). |

### Returns

**Matrix4x4**
The resulting transformation matrix.

### Description

Create a "look at" matrix.

Given a source point, a target point, and an up vector, computes a transformation matrix that corresponds to a camera viewing the target from the source, such that the right-hand vector is perpendicular to the up vector.  
  
The resulting matrix corresponds to `Matrix4x4.TRS(from, Quaternion.LookRotation(to-from, up), Vector3.one)`.  
  
Additional resources: [Matrix4x4.TRS](Matrix4x4.TRS.md), [Quaternion.LookRotation](Quaternion.LookRotation.md), [Camera.worldToCameraMatrix](Camera-worldToCameraMatrix.md), [CommandBuffer.SetViewMatrix](Rendering.CommandBuffer.SetViewMatrix.md).
