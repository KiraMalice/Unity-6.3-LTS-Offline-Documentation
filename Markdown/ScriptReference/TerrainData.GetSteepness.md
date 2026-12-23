---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.GetSteepness.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.GetSteepness.html"
source_sha256: e9252737c0206f464d62430f5b9bc25bcc78f68bd338495b251c7214aaac5576
---

# [TerrainData](TerrainData.md).GetSteepness

## Declaration

```csharp
public float GetSteepness(float x,
float y);
```

### Description

Gets the gradient of the terrain at point (x,y). The gradient's value is always positive.

The `x` and `y` values are normalized coordinates in the range 0 to 1.
