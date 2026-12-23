---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Matrix4x4-lossyScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Matrix4x4-lossyScale.html"
source_sha256: 369449a3b504f96f6d83723be87b6ea852adc3fabff753195fa2693828c52b6a
---

# [Matrix4x4](Matrix4x4.md).lossyScale

## Declaration

```csharp
public Vector3 lossyScale;
```

### Description

Attempts to get a scale value from the matrix. (Read Only)

Scale can only be represented correctly by a 3x3 matrix instead of a 3 component vector, if the given matrix has been skewed for example. `lossyScale` is a convenience property which attempts to match the scale from the matrix as much as possible. If the given matrix is orthogonal, the value will be correct.
