---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh.CreateSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh.CreateSettings.html"
source_sha256: 75d40823ed16757b5f18c74a17d15ee0f98988e2182a7246e32cdae42169a6e0
---

# [NavMesh](AI.NavMesh.md).CreateSettings

## Declaration

```csharp
public static AI.NavMeshBuildSettings CreateSettings();
```

### Returns

**NavMeshBuildSettings**
The created settings.

### Description

Creates and returns a new entry of NavMesh build settings available for runtime NavMesh building.

This is useful for creating and storing settings to use for building NavMeshes for different sized characters.  
  
Additional resources: [NavMeshBuildSettings](AI.NavMeshBuildSettings.md).  
  
The [NavMeshBuildSettings.agentTypeID](AI.NavMeshBuildSettings-agentTypeID.md) will be positive and unique for the created settings.
