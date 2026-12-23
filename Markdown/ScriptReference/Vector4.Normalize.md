---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4.Normalize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4.Normalize.html"
source_sha256: d5b18c1d7588a55062ae05b5ad6f568810553156fc9bef3024b2fe75dcb6c61c
---

# [Vector4](Vector4.md).Normalize

## Declaration

```csharp
public void Normalize();
```

### Description

Makes this vector have a [magnitude](Vector4-magnitude.md) of 1.

When normalized, a vector keeps the same direction but its length is 1.0.  
  
Note that this function will change the current vector. If you
want to keep the current vector unchanged, use [normalized](Vector4-normalized.md) variable.  
  
If this vector is too small to be normalized it will be set to zero.  
  
Additional resources: [normalized](Vector4-normalized.md) property.

---

## Declaration

```csharp
public static Vector4 Normalize(Vector4 a);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The vector to be normalized. |

### Returns

**Vector4**
A new vector with the same direction as the original vector but with a magnitude of 1.0.

### Description

Returns a normalized vector based on the given vector. The normalized vector has a [magnitude](Vector4-magnitude.md) of 1 and is in the same direction as the given vector. Returns a zero vector if the given vector is too small to be normalized.

Note that this does not modify the given vector. To modify and normalize the current vector, use the [Normalize](Vector4.Normalize.md) function without a parameter.  
  
Additional resources: [normalized](Vector4-normalized.md) function.
