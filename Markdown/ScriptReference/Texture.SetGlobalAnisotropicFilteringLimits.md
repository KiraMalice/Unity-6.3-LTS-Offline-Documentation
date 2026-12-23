---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture.SetGlobalAnisotropicFilteringLimits.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture.SetGlobalAnisotropicFilteringLimits.html"
source_sha256: d285f449324c47c2b8c23d7523929da6d4c450c5fc75b4c3911f79a044caf861
---

# [Texture](Texture.md).SetGlobalAnisotropicFilteringLimits

## Declaration

```csharp
public static void SetGlobalAnisotropicFilteringLimits(int forcedMin,
int globalMax);
```

### Description

Sets Anisotropic limits.

ForcedMin value controls the minimal anisotropy level set when Anisotropy is forced.
globalMax value controls the max possible anisotropy level.
set any to -1 to use default values.
