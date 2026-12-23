---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color-operator_ne.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color-operator_ne.html"
source_sha256: d1c16c6c01ee8256b8515174f3c581e728c026a9b6094ec3b378eaa951c6afd1
---

# [Color](Color.md).operator !=

## Declaration

```csharp
public static bool operator !=(Color lhs,
Color rhs);
```

### Description

Returns true if colors are not equal.

Very close color values are treated as being equal. For exact inequality, use !Color.Equals().
