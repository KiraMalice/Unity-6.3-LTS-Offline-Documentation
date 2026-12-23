---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3.SlerpUnclamped.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3.SlerpUnclamped.html"
source_sha256: c148f443cf6cd5fb1eff1e05a1d7e3dace3d764730d6e2e088b7e3878c042cf0
---

# [Vector3](Vector3.md).SlerpUnclamped

## Declaration

```csharp
public static Vector3 SlerpUnclamped(Vector3 a,
Vector3 b,
float t);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The first vector to interpolate between. |
| b | The second vector to interpolate between. |
| t | The amount to interpolate. |

### Returns

**Vector3**
The spherically interpolated vector between `a` and `b`. Values of `t` outside the range [0, 1] extrapolate beyond `a` or `b`.

### Description

Spherically interpolates between two vectors.

Interpolates between `a` and `b` by amount `t`. The difference between this and linear
interpolation (aka, "lerp") is that the vectors are treated as directions rather than points
in space. The direction of the returned vector is interpolated by the angle and its
[magnitude](Vector3-magnitude.md) is interpolated between the magnitudes of `a` and `b`.  
  
**Note:** This static method can slerp beyond the `a` and `b` vectors. This means `t` can be less than zero or greater than one.  
  
Additional resources: [Slerp](Vector3.Slerp.md).
