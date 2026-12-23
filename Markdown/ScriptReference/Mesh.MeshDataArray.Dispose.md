---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshDataArray.Dispose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshDataArray.Dispose.html"
source_sha256: 929fd8bc40a2a2d20c7641db7fe7fd92fb41f99a5328c44c205e1a310ff77e14
---

# [Mesh.MeshDataArray](Mesh.MeshDataArray.md).Dispose

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void Dispose();
```

### Description

Use this method to dispose of the `MeshDataArray` struct.

It is important to dispose of a `MeshDataArray` struct once you have finished working with it. Modifying a Mesh while a `MeshDataArray` struct for that Mesh exists results in memory allocations and data copies. Use [Dispose](Mesh.MeshDataArray.Dispose.md) to dispose of the `MeshDataArray` struct when you have finished using it, or use the C# `using` pattern to do this automatically:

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
            // prints "2"
            Debug.Log(dataArray[0].vertexCount);
        }
    }
}
```

Additional resources: [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md).
