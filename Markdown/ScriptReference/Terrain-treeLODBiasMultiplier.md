---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-treeLODBiasMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-treeLODBiasMultiplier.html"
source_sha256: fa26fad4542fa461a7483895782b49715689c18a859d532e076f0224d846df8c
---

# [Terrain](Terrain.md).treeLODBiasMultiplier

## Declaration

```csharp
public float treeLODBiasMultiplier;
```

### Description

The multiplier to the current LOD bias used for rendering LOD trees (i.e. SpeedTree trees).

The value by default is 1 and must be greater than 0. The exact LOD bias value used by tree rendering is [QualitySettings.lodBias](QualitySettings-lodBias.md) \* value.  
  
The value is not serialized with Terrain component.
