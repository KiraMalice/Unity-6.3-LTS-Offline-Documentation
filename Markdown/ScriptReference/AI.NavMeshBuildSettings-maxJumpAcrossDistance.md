---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildSettings-maxJumpAcrossDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildSettings-maxJumpAcrossDistance.html"
source_sha256: 962e882f8b58b324b816c9d252e6893494b7a772a39d2cb3eda7d2fd68c00434
---

# [NavMeshBuildSettings](AI.NavMeshBuildSettings.md).maxJumpAcrossDistance

## Declaration

```csharp
public float maxJumpAcrossDistance;
```

### Description

Maximum agent jump distance.

Jump-Across link generation is controlled by the Jump Distance parameter. The parameter controls what is the furthest distance that will be connected. Setting the value to 0 will disable the generation.  
  
The trajectory of the jump-across link is defined so that the horizontal travel is more than 2\*agentRadius and less than Jump Distance. In addition the landing location must not be further than voxelSize from the level of the start location.
