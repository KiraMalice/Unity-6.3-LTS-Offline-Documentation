---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildSource.html"
source_sha256: df8a937f5fc66ca771bd64b10868c185f1bffcadf3a8303cd5ec22af24f14040
---

# NavMeshBuildSource

struct in
UnityEngine.AI

/

Implemented in:[UnityEngine.AIModule](UnityEngine.AIModule.md)

## Declaration

```csharp

```

### Description

The input to the NavMesh builder is a list of NavMesh build sources.

Their shape can be one of the following: mesh, terrain, box, sphere, or capsule. Each of them is described by a NavMeshBuildSource struct.  
  
You can specify a build source by filling a NavMeshBuildSource struct and adding that to the list of sources that are passed to the bake function. Alternatively, you can use the collect API to quickly create NavMesh build sources from available render meshes or physics colliders. See [NavMeshBuilder.CollectSources](AI.NavMeshBuilder.CollectSources.md).  
  
If you use this function at runtime, any meshes with read/write access disabled will not be processed or included in the final NavMesh. See [Mesh.isReadable](Mesh-isReadable.md).

```csharp
using UnityEngine;
using UnityEngine.AI;

public class Example : MonoBehaviour
{
    // Make a build source for a box in local space
    public NavMeshBuildSource BoxSource10x10()
    {
        var src = new NavMeshBuildSource();
        src.transform = transform.localToWorldMatrix;
        src.shape = NavMeshBuildSourceShape.Box;
        src.size = new Vector3(10.0f, 0.1f, 10.0f);
        return src;
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [area](AI.NavMeshBuildSource-area.md) | Describes the area type of the NavMesh surface for this object. |
| [component](AI.NavMeshBuildSource-component.md) | Points to the owning component - if available, otherwise null. |
| [generateLinks](AI.NavMeshBuildSource-generateLinks.md) | Enables the links generation for this object. |
| [shape](AI.NavMeshBuildSource-shape.md) | The type of the shape this source describes. Additional resources: NavMeshBuildSourceShape. |
| [size](AI.NavMeshBuildSource-size.md) | Describes the dimensions of the shape. |
| [sourceObject](AI.NavMeshBuildSource-sourceObject.md) | Describes the object referenced for Mesh and Terrain types of input sources. |
| [transform](AI.NavMeshBuildSource-transform.md) | Describes the local to world transformation matrix of the build source. That is, position and orientation and scale of the shape. |
