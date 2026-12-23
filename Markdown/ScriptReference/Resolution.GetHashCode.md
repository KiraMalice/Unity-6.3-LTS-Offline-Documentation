---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Resolution.GetHashCode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Resolution.GetHashCode.html"
source_sha256: 31b3ec191626ac26f71fe50c6c2a11d6f2e396c24c145d11c64f62b1b3e10223
---

# [Resolution](Resolution.md).GetHashCode

## Declaration

```csharp
public int GetHashCode();
```

### Returns

**int**
Hash code of the resolution.

### Description

Returns the hash code for this resolution.

The hash code is computed from the width, height, and refresh rate, so resolutions that are equal have equal hash codes.
