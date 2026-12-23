---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshObstacle-carveOnlyStationary.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshObstacle-carveOnlyStationary.html"
source_sha256: ceccd4ee94af5390adc4ed6ec8b4862ab6ad42738f06be4666cffd6f5718fe99
---

# [NavMeshObstacle](AI.NavMeshObstacle.md).carveOnlyStationary

## Declaration

```csharp
public bool carveOnlyStationary;
```

### Description

Should this obstacle be carved when it is constantly moving?

When this property is enabled, the obstacle will carve a hole only when it is stationary. There will be no hole carved when the object is moving. See [carving](AI.NavMeshObstacle-carving.md) for full description of different carving behaviors.
