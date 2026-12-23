---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingSettings-packingAttempts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingSettings-packingAttempts.html"
source_sha256: ae9b0fd7c6a8a5104eb8b0012afe7beb915b0066342967127bbcdbb6d23c9f28
---

# [LightingSettings](LightingSettings.md).packingAttempts

[Switch to Manual](../Manual/class-LightingSettings.md "Go to LightingSettings Component in the Manual")

## Declaration

```csharp
public int packingAttempts;
```

### Description

The number of packing attempts before determining the most efficient layout.

Higher values may produce more efficient layouts but take longer to calculate.  
  
This setting only has an effect when using [LightingSettings.LightmapPackingMethod.XAtlas](LightingSettings.LightmapPackingMethod.XAtlas.md).  
  
Additional resources: [LightingSettings.lightmapPackingMethod](LightingSettings-lightmapPackingMethod.md), [LightingSettings.lightmapPackingMode](LightingSettings-lightmapPackingMode.md).
