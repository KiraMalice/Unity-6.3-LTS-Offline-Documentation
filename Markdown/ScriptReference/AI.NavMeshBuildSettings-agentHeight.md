---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildSettings-agentHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildSettings-agentHeight.html"
source_sha256: 02eb12cc9ee4b1493678d3753e0c735055b97090841a9937d29900e3a6f82c3f
---

# [NavMeshBuildSettings](AI.NavMeshBuildSettings.md).agentHeight

## Declaration

```csharp
public float agentHeight;
```

### Description

The height of the agent for baking in world units.

NavMesh will be removed from areas with a ceiling lower than this height. The build process does some quantization, so make sure that spaces you intend to be walkable have some extra head room.
