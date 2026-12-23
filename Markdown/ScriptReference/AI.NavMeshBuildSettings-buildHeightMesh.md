---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildSettings-buildHeightMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildSettings-buildHeightMesh.html"
source_sha256: 85605642ba942348005dc631adb7f979a310c300c00561074c7a337ceebcb272
---

# [NavMeshBuildSettings](AI.NavMeshBuildSettings.md).buildHeightMesh

## Declaration

```csharp
public bool buildHeightMesh;
```

### Description

Enables the creation of additional data needed to determine the height at any position on the NavMesh more accurately.

The NavMesh Agent is constrained to the surface of the NavMesh as it navigates. Since the NavMesh is an approximation of the walkable space, some features are evened out when the NavMesh is built. For example, stairs may appear as a slope in the NavMesh. If you need accurate placement of the agent for your game, enable height mesh building when you build the NavMesh. Note that building the height mesh will take up memory and processing at runtime, and it increases the time needed to bake the NavMesh.  
  
The current implementation of the height mesh has the following limitations:

- It can construct height data for a Terrain only when its horizontal plane is parallel to the XZ plane of the NavMesh.
- During a NavMesh update, if the build setting "preserveTilesOutsideBounds" is true the height mesh will not be created and if it already exists, will be removed.

This property is available as of Unity 2022.2. It will be correctly compiled in scripts when the `UNITY_2022_2_OR_NEWER` symbol is [defined by the engine](../Manual/platform-dependent-compilation.md).  
  
Additional resources: [NavMeshSurface Advanced Settings](https://docs.unity3d.com/Packages/com.unity.ai.navigation@1.0/manual/NavMeshSurface.html#advanced-settings)
