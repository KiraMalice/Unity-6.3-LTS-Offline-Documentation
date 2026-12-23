---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RefreshRate-operator_ne.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RefreshRate-operator_ne.html"
source_sha256: 9749b4906e1f64578a232c8a865700a266c73b97c33b865938a78b954474d562
---

# [RefreshRate](RefreshRate.md).operator !=

## Declaration

```csharp
public static bool operator !=(RefreshRate lhs,
RefreshRate rhs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lhs | Refresh rate to compare on the left side. |
| rhs | Refresh rate to compare on the right side. |

### Returns

**bool**
True if the refresh rates represent different values, otherwise false.

### Description

Returns true if two refresh rates are unequal.

Refresh rates are compared as ratios. For example, a refresh rate of 120/2 is equal to a refresh rate of 60/1.  
  
Additional resources: [Equals](RefreshRate.Equals.md)
