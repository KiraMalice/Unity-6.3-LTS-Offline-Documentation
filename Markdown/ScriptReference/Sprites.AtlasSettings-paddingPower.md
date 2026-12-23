---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Sprites.AtlasSettings-paddingPower.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Sprites.AtlasSettings-paddingPower.html"
source_sha256: 51b9c3f3fa4e87bfe5d0875757edff6923dc930559b0da510d4a2fe3c64216d2
---

# [AtlasSettings](Sprites.AtlasSettings.md).paddingPower

## Declaration

```csharp
public uint paddingPower;
```

### Description

The amount of extra padding between packed sprites.

Expressed as the power of 2 minus 1 (i.e. paddingPower of 0 enforces a 2 pixel gap between, paddingPower of 1 - 4 pixel gap, paddingPower of 2 - 8 pixel gap, etc.). This can be used to prevent sprites from bleeding into each other in lower mip levels.
