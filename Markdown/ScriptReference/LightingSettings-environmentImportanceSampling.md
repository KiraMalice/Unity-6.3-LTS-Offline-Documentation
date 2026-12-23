---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingSettings-environmentImportanceSampling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingSettings-environmentImportanceSampling.html"
source_sha256: ad7f8dbfdd8a11d1ed81bc32e3bcb8c09eb07aa8129839b9b9e5894faaa93e01
---

# [LightingSettings](LightingSettings.md).environmentImportanceSampling

[Switch to Manual](../Manual/class-LightingSettings.md "Go to LightingSettings Component in the Manual")

## Declaration

```csharp
public bool environmentImportanceSampling;
```

### Description

Determines whether Progressive Lightmappers use importance sampling when they sample environment lighting while baking.

Using importance sampling for environment lighting can reduce noise and produce cleaner bake results. In certain low frequency environments, importance sampling can produce noisy results.
