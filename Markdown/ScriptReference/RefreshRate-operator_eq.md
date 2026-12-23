---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RefreshRate-operator_eq.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RefreshRate-operator_eq.html"
source_sha256: 599176befccb0e01f1d2d3bcdd8320bb7817f959111c75ff2ef95ee8dd224574
---

# [RefreshRate](RefreshRate.md).operator ==

## Declaration

```csharp
public static bool operator ==(RefreshRate lhs,
RefreshRate rhs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lhs | Refresh rate to compare on the left side. |
| rhs | Refresh rate to compare on the right side. |

### Returns

**bool**
True if both refresh rates represent the same value, otherwise false.

### Description

Returns true if two refresh rates are equal.

Refresh rates are compared as ratios. For example, a refresh rate of 120/2 is equal to a refresh rate of 60/1.  
  
Additional resources: [Equals](RefreshRate.Equals.md)
