---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3-normalized.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3-normalized.html"
source_sha256: 8e8111908d000f49913c1ca0942a76ee1fc15145030a39beeb0bdb9a0de3292d
---

# [Vector3](Vector3.md).normalized

## Declaration

```csharp
public Vector3 normalized;
```

### Description

The unit vector in the direction of the current vector.

This property holds a normalized vector based on the current vector. The normalized vector has a [magnitude](Vector3-magnitude.md) of 1 and is in the same direction as the current vector.
If the current vector is too small to be normalized, then the value of `normalized` is the zero vector. A vector is too small to be normalized if it is considered [equal](Vector3-equal.md) to the zero vector.
Note that this does not modify the current vector. To modify and normalize the current vector, use the instance version of the [Normalize](Vector3.Normalize.md) method.  
  
Additional resources: [Normalize](Vector3.Normalize.md).
