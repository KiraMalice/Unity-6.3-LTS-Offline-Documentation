---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShaderTagId.GetHashCode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShaderTagId.GetHashCode.html"
source_sha256: 1c8acb265f915405c1f76cfa547a4b39e5e53dc04c047f71c99c2b009c412bcf
---

# [ShaderTagId](Rendering.ShaderTagId.md).GetHashCode

## Declaration

```csharp
public int GetHashCode();
```

### Returns

**int**
The hash code of this `ShaderTagId`.

### Description

Converts this `ShaderTagId` to a hash code.

Allows this struct to be used efficiently in data structures which rely on hashing (`System.Collections.Generic.HashSet`, for example).
The hash is based on the string this identifier refers to.
