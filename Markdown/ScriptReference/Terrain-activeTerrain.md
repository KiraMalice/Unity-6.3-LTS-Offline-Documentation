---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-activeTerrain.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-activeTerrain.html"
source_sha256: cbc7a0c6e900e0851f3705dba8f554dab8d8d4ff2f8ce5dd5bd71b990c76e7ef
---

# [Terrain](Terrain.md).activeTerrain

## Declaration

```csharp
public static Terrain activeTerrain;
```

### Description

The active Terrain. This is a convenient function to get to the main Terrain in the Scene.

If you have multiple active Terrains, this returns only one of them. If you need all the terrains in the scene, use [Terrain.activeTerrains](Terrain-activeTerrains.md) instead. A terrain is active when the component that represents it is enabled and the GameObject it is on is active.
