---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RefreshRate.GetHashCode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RefreshRate.GetHashCode.html"
source_sha256: 966d09bd7fe39db02b8c7bba992301d6f46518deffae84feb8052bf18b0035af
---

# [RefreshRate](RefreshRate.md).GetHashCode

## Declaration

```csharp
public int GetHashCode();
```

### Returns

**int**
Hash code of the refresh rate.

### Description

Returns the hash code for this refresh rate.

The hash code is computed from the reduced fraction, so refresh rates that are equal have equal hash codes even if their numerators and denominators differ.
