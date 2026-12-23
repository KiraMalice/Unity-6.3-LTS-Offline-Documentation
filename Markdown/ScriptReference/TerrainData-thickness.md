---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData-thickness.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData-thickness.html"
source_sha256: d43aac47e54ddc3becf78beaf629ce4bc6b90d49bbac400527298124f6ed68d6
---

**Method group is Obsolete**

# [TerrainData](TerrainData.md).thickness

## Declaration

```csharp
Obsolete 

public float thickness;
```

### Description

The thickness of the terrain used for collision detection.

This lets the physics engine know how thick the Terrain is when used with a TerrainCollider. Any other colliders which are no less then thickness units underneath the Terrain will be considered to collide with the terrain, and will be moved above the terrain.
