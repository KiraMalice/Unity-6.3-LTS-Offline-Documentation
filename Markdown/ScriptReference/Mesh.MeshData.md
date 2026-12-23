---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData.html"
source_sha256: 3a203390cd336af1d261b7ea02f3bfb12801ae86b279ebf8ca6f5accba0c372d
---

# MeshData

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp

```

### Description

A struct containing Mesh data for C# Job System access.

Use a `MeshData` struct to access, process and create Meshes in the C# Job System. There are two types of `MeshData` struct: read-only `MeshData` structs that allow read-only access to Mesh data from the C# Job System, and writeable `MeshData` structs that allow you to create Meshes from the C# Job System.  
  
**Read-only MeshData**  
  
When you pass one or more Meshes to [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md), Unity returns a [MeshDataArray](Mesh.MeshDataArray.md) of read-only `MeshData` structs. You can access the resulting `MeshDataArray` and `MeshData` structs from any thread. Creating a `MeshDataArray` has some overhead for memory tracking and safety reasons, so it is more efficient to make a single call to [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md) and request multiple `MeshData` structs in the same `MeshDataArray` than it is to make multiple calls to [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md).  
  
Each `MeshData` struct contains a read-only snapshot of data for a given Mesh. You can use [GetIndexData](Mesh.MeshData.GetIndexData.md) and [GetVertexData](Mesh.MeshData.GetVertexData.md) to access the raw read-only Mesh data without any memory allocations, data copies or format conversions. You need to know the exact Mesh data layout to do this: for instance, the presence and formats of all the mesh vertex attributes.
You can use [GetColors](Mesh.MeshData.GetColors.md), [GetIndices](Mesh.MeshData.GetIndices.md), [GetNormals](Mesh.MeshData.GetNormals.md), [GetTangents](Mesh.MeshData.GetTangents.md), [GetUVs](Mesh.MeshData.GetUVs.md), and [GetVertices](Mesh.MeshData.GetVertices.md) to copy the read-only Mesh data into pre-existing arrays. These methods also perform data format conversions if needed. For example, if the read-only `MeshData` struct uses [VertexAttributeFormat.Float16](Rendering.VertexAttributeFormat.Float16.md) normals and you call [GetNormals](Mesh.MeshData.GetNormals.md), the normals will be converted into [Vector3](Vector3.md) normals in the destination array.  
  
You must dispose of the `MeshDataArray` once you have finished working with it. Calling [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md) does not cause any memory allocations or data copies by default, as long as you dispose of the `MeshDataArray` before modifying the Mesh. However, if you call [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md) and then modify the Mesh while the `MeshDataArray` exists, Unity must copy the `MeshDataArray` into a new memory allocation. In addition to this, if you call [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md) and then modify the Mesh, your modifications are not reflected in the `MeshData` structs.  
  
Use [Dispose](Mesh.MeshDataArray.Dispose.md) to dispose of the `MeshDataArray`, or use the C# `using` pattern to do this automatically:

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

**Writeable MeshData**
  
  
Use [Mesh.AllocateWritableMeshData](Mesh.AllocateWritableMeshData.md) to obtain a [MeshDataArray](Mesh.MeshDataArray.md) of writeable `MeshData` structs. You can access the resulting `MeshDataArray` and `MeshData` structs from any thread. Creating a `MeshDataArray` has some overhead for memory tracking and safety reasons, so it is more efficient to make a single call to [Mesh.AllocateWritableMeshData](Mesh.AllocateWritableMeshData.md) and request multiple `MeshData` structs in the same `MeshDataArray` than it is to make multiple calls to [Mesh.AllocateWritableMeshData](Mesh.AllocateWritableMeshData.md).  
  
You can populate writeable `MeshData` structs with data to create new Meshes. Use [Mesh.MeshData.SetVertexBufferParams](Mesh.MeshData.SetVertexBufferParams.md) to set the vertex buffer size and layout, and then write to the array returned by [Mesh.MeshData.GetVertexData](Mesh.MeshData.GetVertexData.md) to set the vertices. Use [Mesh.MeshData.SetIndexBufferParams](Mesh.MeshData.SetIndexBufferParams.md) to set the index buffer size and format, and then write to the array returned by [Mesh.MeshData.GetIndexData](Mesh.MeshData.GetIndexData.md) to set the indices. Write to [Mesh.MeshData.subMeshCount](Mesh.MeshData-subMeshCount.md) to set the number of sub meshes, and then use [Mesh.MeshData.SetSubMesh](Mesh.MeshData.SetSubMesh.md) to set sub mesh data.  
  
When you have populated the writeable `MeshData` struct with your data, use [Mesh.ApplyAndDisposeWritableMeshData](Mesh.ApplyAndDisposeWritableMeshData.md) to apply the data to [Mesh](Mesh.md) objects and automatically dispose of the `MeshDataArray`.

```csharp
using UnityEngine;
using UnityEngine.Rendering;
using Unity.Collections;

[RequireComponent(typeof(MeshFilter))]
public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        // Allocate mesh data for one mesh.
        var dataArray = Mesh.AllocateWritableMeshData(1);
        var data = dataArray[0];

        // Tetrahedron vertices with positions and normals.
        // 4 faces with 3 unique vertices in each -- the faces
        // don't share the vertices since normals have to be
        // different for each face.
        data.SetVertexBufferParams(12,
            new VertexAttributeDescriptor(VertexAttribute.Position),
            new VertexAttributeDescriptor(VertexAttribute.Normal, stream: 1));

        // Four tetrahedron vertex positions:
        var sqrt075 = Mathf.Sqrt(0.75f);
        var p0 = new Vector3(0, 0, 0);
        var p1 = new Vector3(1, 0, 0);
        var p2 = new Vector3(0.5f, 0, sqrt075);
        var p3 = new Vector3(0.5f, sqrt075, sqrt075 / 3);

        // The first vertex buffer data stream is just positions;
        // fill them in.
        NativeArray<Vector3> pos = data.GetVertexData<Vector3>();
        pos[0] = p0; pos[1] = p1; pos[2] = p2;
        pos[3] = p0; pos[4] = p2; pos[5] = p3;
        pos[6] = p2; pos[7] = p1; pos[8] = p3;
        pos[9] = p0; pos[10] = p3; pos[11] = p1;

        // Note: normals will be calculated later in RecalculateNormals.
        // Tetrahedron index buffer: 4 triangles, 3 indices per triangle.
        // All vertices are unique so the index buffer is just a
        // 0,1,2,...,11 sequence.
        data.SetIndexBufferParams(12, IndexFormat.UInt16);
        NativeArray<ushort> indexBuffer = data.GetIndexData<ushort>();
        for (ushort i = 0; i < indexBuffer.Length; ++i)
            indexBuffer[i] = i;

        // One sub-mesh with all the indices.
        data.subMeshCount = 1;
        data.SetSubMesh(0, new SubMeshDescriptor(0, indexBuffer.Length));
        
        // Create the mesh and apply data to it:
        var mesh = new Mesh();
        mesh.name = "Tetrahedron";
        Mesh.ApplyAndDisposeWritableMeshData(dataArray, mesh);
        mesh.RecalculateNormals();
        mesh.RecalculateBounds();
        GetComponent<MeshFilter>().mesh = mesh;
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [indexFormat](Mesh.MeshData-indexFormat.md) | Gets the format of the index buffer data in the MeshData. (Read Only) |
| [lodCount](Mesh.MeshData-lodCount.md) | Number of levels of detail in this mesh. |
| [lodSelectionCurve](Mesh.MeshData-lodSelectionCurve.md) | A struct containing values for lodBias and lodSlope. Unity uses these values when calculating which Mesh LOD level to select. |
| [subMeshCount](Mesh.MeshData-subMeshCount.md) | The number of sub-meshes in the MeshData. |
| [vertexBufferCount](Mesh.MeshData-vertexBufferCount.md) | Gets the number of vertex buffers in the MeshData. (Read Only) |
| [vertexCount](Mesh.MeshData-vertexCount.md) | Gets the number of vertices in the MeshData. (Read Only) |

### Public Methods

| Method | Description |
| --- | --- |
| [GetColors](Mesh.MeshData.GetColors.md) | Populates an array with the vertex colors from the MeshData. |
| [GetIndexData](Mesh.MeshData.GetIndexData.md) | Gets raw data from the index buffer of the MeshData. |
| [GetIndices](Mesh.MeshData.GetIndices.md) | Populates an array with the indices for a given sub-mesh from the MeshData. |
| [GetLod](Mesh.MeshData.GetLod.md) | Gets a Mesh LOD range (index start and index count) for a given Mesh LOD. |
| [GetNormals](Mesh.MeshData.GetNormals.md) | Populates an array with the vertex normals from the MeshData. |
| [GetSubMesh](Mesh.MeshData.GetSubMesh.md) | Gets data about a given sub-mesh in the MeshData. |
| [GetTangents](Mesh.MeshData.GetTangents.md) | Populates an array with the vertex tangents from the MeshData. |
| [GetUVs](Mesh.MeshData.GetUVs.md) | Populates an array with the UVs from the MeshData. |
| [GetVertexAttributeDimension](Mesh.MeshData.GetVertexAttributeDimension.md) | Gets the dimension of a given vertex attribute in the MeshData. |
| [GetVertexAttributeFormat](Mesh.MeshData.GetVertexAttributeFormat.md) | Gets the format of a given vertex attribute in the MeshData. |
| [GetVertexAttributeOffset](Mesh.MeshData.GetVertexAttributeOffset.md) | Gets the offset within a vertex buffer stream of a given vertex data attribute on this MeshData. |
| [GetVertexAttributeStream](Mesh.MeshData.GetVertexAttributeStream.md) | Get the vertex buffer stream index of a specific vertex data attribute on this MeshData. |
| [GetVertexBufferStride](Mesh.MeshData.GetVertexBufferStride.md) | Get the vertex buffer stream stride in bytes. |
| [GetVertexData](Mesh.MeshData.GetVertexData.md) | Gets raw data for a given vertex buffer stream format in the MeshData. |
| [GetVertices](Mesh.MeshData.GetVertices.md) | Populates an array with the vertex positions from the MeshData. |
| [HasVertexAttribute](Mesh.MeshData.HasVertexAttribute.md) | Checks if a given vertex attribute exists in the MeshData. |
| [SetIndexBufferParams](Mesh.MeshData.SetIndexBufferParams.md) | Sets the index buffer size and format of the Mesh that Unity creates from the MeshData. |
| [SetLod](Mesh.MeshData.SetLod.md) | Set a Mesh LOD range for a given submesh and level of detail. |
| [SetSubMesh](Mesh.MeshData.SetSubMesh.md) | Sets the data for a sub-mesh of the Mesh that Unity creates from the MeshData. |
| [SetVertexBufferParams](Mesh.MeshData.SetVertexBufferParams.md) | Sets the vertex buffer size and layout of the Mesh that Unity creates from the MeshData. |
