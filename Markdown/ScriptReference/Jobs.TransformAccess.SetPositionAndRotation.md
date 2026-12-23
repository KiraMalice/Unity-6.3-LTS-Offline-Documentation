---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Jobs.TransformAccess.SetPositionAndRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Jobs.TransformAccess.SetPositionAndRotation.html"
source_sha256: a86800cd4091b0223ae8c1f1cf7ad7621b6abc507b31d57fddef52d3373a616b
---

# [TransformAccess](Jobs.TransformAccess.md).SetPositionAndRotation

## Declaration

```csharp
public void SetPositionAndRotation(Vector3 position,
Quaternion rotation);
```

### Description

Sets the world space position and rotation of the transform.

When setting both the position and rotation of a transform, calling this method is more efficient than assigning to position and rotation
individually.
