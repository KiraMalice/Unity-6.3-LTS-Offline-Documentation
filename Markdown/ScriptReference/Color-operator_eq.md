---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color-operator_eq.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color-operator_eq.html"
source_sha256: 66d869d3c783ed14289286b485350c8ee7efa8ef3717033af637f20613ac9308
---

# [Color](Color.md).operator ==

## Declaration

```csharp
public static bool operator ==(Color lhs,
Color rhs);
```

### Description

Returns true if two Colors are approximately equal.

To allow for floating point inaccuracies, the two Colors are considered equal if the magnitude of their difference is less than 1e-5. If you want an exact equality check, use Color.Equals().
