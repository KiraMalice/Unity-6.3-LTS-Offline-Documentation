---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildSettings.ValidationReport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildSettings.ValidationReport.html"
source_sha256: ce196efc163565a965d2de899016bf86c938688b47099b49dd4920a7c86b8c91
---

# [NavMeshBuildSettings](AI.NavMeshBuildSettings.md).ValidationReport

## Declaration

```csharp
public string[] ValidationReport(Bounds buildBounds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildBounds | Describes the volume to build NavMesh for. |

### Returns

**string[]**
The list of violated constraints.

### Description

Validates the properties of NavMeshBuildSettings.

Returns a string of violated constraints. - and suggestions for changes for the current values in the build settings and the provided bounds for building the NavMesh.  
  
An empty array is returned if all internal constraints are satisfied.  
  
Some of the settings which you can specify in the [NavMeshBuildSettings](AI.NavMeshBuildSettings.md) struct are coupled to each other, meaning there are constraints on the values based on other values. For example, it’s not valid for [agentClimb](AI.NavMeshBuildSettings-agentClimb.md) to be larger than [agentHeight](AI.NavMeshBuildSettings-agentHeight.md). Another invalid case is when the vertical size of the buildBounds exceeds the height of 65535 voxel units.  
  
You can use this function to check if the values in [NavMeshBuildSettings](AI.NavMeshBuildSettings.md) violate any of the constraints, before starting the NavMesh building process.  
  
Ignoring the violated constraints might give unexpected results when building a NavMesh, but will still produce a NavMesh.
