---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4-normalized.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4-normalized.html"
source_sha256: f705fe8d019abdcd4ddaa8db56dda1ce5dee66ceac617622c8b51eb768dc3c79
---

# [Vector4](Vector4.md).normalized

## Declaration

```csharp
public Vector4 normalized;
```

### Description

Creates a normalized copy of a vector based on the current vector.

The normalized vector has a [magnitude](Vector4-magnitude.md) of 1 and is in the same direction as the current vector. Returns a zero vector if the current vector is too small to be normalized. This property doesn't modify the current vector. To modify and normalize the current vector, use the [Normalize](Vector4.Normalize.md) method.  
  
Additional resources: [Normalize](Vector4.Normalize.md) method.
