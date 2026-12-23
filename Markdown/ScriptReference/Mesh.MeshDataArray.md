---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshDataArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshDataArray.html"
source_sha256: 02720747adbc2347330d61e7185447436926e5b242c186398d8b18530df8d636
---

# MeshDataArray

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp

```

### Description

An array of Mesh data snapshots for C# Job System access.

Access to most Unity objects is not thread-safe, so in order to efficiently process or create meshes from the C# Job System,
use the `MeshDataArray` and `MeshData` structs.  
  
You can use [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md) for read-only access to mesh data of multiple meshes, and
[Mesh.AllocateWritableMeshData](Mesh.AllocateWritableMeshData.md) together with [Mesh.ApplyAndDisposeWritableMeshData](Mesh.ApplyAndDisposeWritableMeshData.md) for creating new meshes.  
  
A single `MeshDataArray` struct represents snapshot of mesh data of multiple meshes. Use [Length](Mesh.MeshDataArray.Length.md) and [index operator](Mesh.MeshDataArray.Index_operator.md) to access data of an individual Mesh. Memory allocation
and C# Job System safety tracking is built into `MeshDataArray` struct, so that the tracking overhead is minimal
when working with multiple meshes at the same time. It is thus much more efficient to use a single `MeshDataArray/`
struct for multiple meshes, than to operate on several individual structs.  
  
It is important to dispose of a `MeshDataArray` struct once you have finished working with it. Use
[Dispose](Mesh.MeshDataArray.Dispose.md) to dispose of the struct when you have finished using it, or
use the C# `using` pattern to do this automatically:

```csharp
using Unity.Collections;
using UnityEngine;
public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        var mesh = new Mesh();
        mesh.vertices = new[] {Vector3.one, Vector3.zero};
        using (var dataArray = Mesh.AcquireReadOnlyMeshData(mesh))
        {
            var data = dataArray[0];
            // prints "2"
            Debug.Log(data.vertexCount);
            var gotVertices = new NativeArray<Vector3>(mesh.vertexCount, Allocator.TempJob);
            data.GetVertices(gotVertices);
            // prints "(1.0, 1.0, 1.0)" and "(0.0, 0.0, 0.0)"
            foreach (var v in gotVertices)
                Debug.Log(v);
            gotVertices.Dispose();
        }
    }
}
```

Additional resources: [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md), [Mesh.AllocateWritableMeshData](Mesh.AllocateWritableMeshData.md), [Mesh.ApplyAndDisposeWritableMeshData](Mesh.ApplyAndDisposeWritableMeshData.md), [MeshData](Mesh.MeshData.md).

### Properties

| Property | Description |
| --- | --- |
| [Length](Mesh.MeshDataArray.Length.md) | Number of Mesh data elements in the MeshDataArray. |
| [this[int]](Mesh.MeshDataArray.Index_operator.md) | Access MeshDataArray element by an index. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Mesh.MeshDataArray.Dispose.md) | Use this method to dispose of the MeshDataArray struct. |
