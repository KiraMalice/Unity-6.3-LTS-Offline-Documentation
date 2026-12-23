---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2-normalized.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2-normalized.html"
source_sha256: 43cd60397cd73b682819ce96babe005043489c9087eee31863fbf57fd722b128
---

# [Vector2](Vector2.md).normalized

## Declaration

```csharp
public Vector2 normalized;
```

### Description

Returns a normalized vector based on the current vector. The normalized vector has a [magnitude](Vector2-magnitude.md) of 1 and is in the same direction as the current vector. Returns a zero vector If the current vector is too small to be normalized.

Note that this does not modify the current vector. To modify and normalize the current vector, use the [Normalize](Vector2.Normalize.md) function.  
  
Additional resources: [Normalize](Vector2.Normalize.md) function.
