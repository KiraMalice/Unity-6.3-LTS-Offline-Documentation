---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Matrix4x4.MultiplyVector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Matrix4x4.MultiplyVector.html"
source_sha256: f36ad880f8b81c2b627e166c45b3eccc79df7553bea036f2c6cfd7bb41132979
---

# [Matrix4x4](Matrix4x4.md).MultiplyVector

## Declaration

```csharp
public Vector3 MultiplyVector(Vector3 vector);
```

### Description

Transforms a direction by this matrix.

This function is similar to [MultiplyPoint](Matrix4x4.MultiplyPoint.md); but it transforms
directions and not positions. When transforming a direction, only
the rotation part of the matrix is taken into account.  
  
Additional resources: [MultiplyPoint](Matrix4x4.MultiplyPoint.md), [MultiplyPoint3x4](Matrix4x4.MultiplyPoint3x4.md).
