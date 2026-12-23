---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Resolution-operator_ne.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Resolution-operator_ne.html"
source_sha256: 3bec3484a86821465d37ae086449652f8ad5898c90f26b940d1ec540cd1365d8
---

# [Resolution](Resolution.md).operator !=

## Declaration

```csharp
public static bool operator !=(Resolution lhs,
Resolution rhs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lhs | Resolution to compare on the left side. |
| rhs | Resolution to compare on the right side. |

### Returns

**bool**
True if the resolutions differ in width, height, or refresh rate, otherwise false.

### Description

Returns true if two resolutions are unequal.

Additional resources: [Equals](Resolution.Equals.md)
