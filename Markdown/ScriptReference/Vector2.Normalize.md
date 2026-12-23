---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2.Normalize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2.Normalize.html"
source_sha256: 77b5b1ed811059f97e671308247609cae213b3cd0535adec7707e6707da31599
---

# [Vector2](Vector2.md).Normalize

## Declaration

```csharp
public void Normalize();
```

### Description

Makes this vector have a [magnitude](Vector2-magnitude.md) of 1.

When normalized, a vector keeps the same direction but its length is 1.0.  
  
Note that this function will change the current vector. If you
want to keep the current vector unchanged, use [normalized](Vector2-normalized.md) variable.  
  
If this vector is too small to be normalized it will be set to zero.  
  
Additional resources: [normalized](Vector2-normalized.md) variable.

---

## Declaration

```csharp
public static Vector2 Normalize(Vector2 value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The vector to normalize. |

### Returns

**Vector2**
A new vector with the same direction as `value` but with a magnitude of 1. If `value` is too small to be normalized, the result is the zero vector.

### Description

Creates a normalized copy of the given vector.
