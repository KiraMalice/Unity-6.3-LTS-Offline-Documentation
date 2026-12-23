---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3.Normalize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3.Normalize.html"
source_sha256: 9bec86e9b52d6887d96ac01af5e179790949b4533e7dd4f2b5caefdc0a67b691
---

# [Vector3](Vector3.md).Normalize

## Declaration

```csharp
public void Normalize();
```

### Description

Normalizes the magnitude of the current vector to 1 while maintaining the direction.

This method converts the current vector to a unit vector. The converted vector has a [magnitude](Vector3-magnitude.md) of 1 and is in the same direction. Only the magnitude of the vector changes.  
  
 The vector components can be positive or negative. After normalization, the vector lies on the unit sphere, so its length is 1, and each component can be anywhere between −1 and 1 depending on direction.  
  
 If the current vector is too small to be normalized, then this method sets the current vector to the zero vector. A vector is too small to be normalized if it is considered [equal](Vector3-equal.md) to the zero vector.  
  
 **Note**: This method changes the current vector. If you want to keep the current vector unchanged, use [normalized](Vector3-normalized.md) variable or the static version of this method.  
  
 Additional resources: [normalized](Vector3-normalized.md).

---

## Declaration

```csharp
public static Vector3 Normalize(Vector3 value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The vector to be normalized. |

### Returns

**Vector3**
A new vector with the same direction as the original vector but with a magnitude of 1.0.

### Description

Creates a normalized copy of the given vector.

Returns a normalized vector based on the given vector. The normalized vector has a [magnitude](Vector3-magnitude.md) of 1 and is in the same direction as the given vector.  
  
 The vector components can be positive or negative. After normalization, the vector lies on the unit sphere, so its length is 1, and each component can be anywhere between −1 and 1 depending on direction.  
  
 If the given vector is too small to be normalized, then this function returns the zero vector. A vector is too small to be normalized if it is considered [equal](Vector3-equal.md) to the zero vector.  
  
 **Note**: This method doesn't modify the given vector. To modify and normalize the current vector, use the instance version of this method, with no parameter.  
  
 Additional resources: [normalized](Vector3-normalized.md).
