---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-castShadows.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-castShadows.html"
source_sha256: 2b56e95c64e942e55951afc51a2bbc1c9e115ad21d8a7c659bf09f5ba44bf61c
---

**Method group is Obsolete**

# [Terrain](Terrain.md).castShadows

## Declaration

```csharp
Obsolete 

public bool castShadows;
```

### Description

Should terrain cast shadows?.

[castShadows](Terrain-castShadows.md) is obsolete. Instead you should use [shadowCastingMode](Terrain-shadowCastingMode.md) which allows setting all shadow casting modes. Setting castShadows to true sets shadowCastingMode to [ShadowCastingMode.TwoSided](Rendering.ShadowCastingMode.TwoSided.md). Setting it to false sets shadowCastingMode to [ShadowCastingMode.Off](Rendering.ShadowCastingMode.Off.md).
