---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData.SetVertexBufferParams.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData.SetVertexBufferParams.html"
source_sha256: f1c84f547c5b541c8558a60868e762c3640fe148c4a6cb9c7c3efb6f43437726
---

# [Mesh.MeshData](Mesh.MeshData.md).SetVertexBufferParams

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void SetVertexBufferParams(int vertexCount,
params VertexAttributeDescriptor[] attributes);
```

## Declaration

```csharp
public void SetVertexBufferParams(int vertexCount,
NativeArray<VertexAttributeDescriptor> attributes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertexCount | The number of vertices in the Mesh. |
| attributes | Layout of the vertex data: which attributes are present, their data types and so on. |

### Description

Sets the vertex buffer size and layout of the Mesh that Unity creates from the `MeshData`.

Use this function to set vertex buffer size and layout for newly created Mesh data (see [Mesh.AllocateWritableMeshData](Mesh.AllocateWritableMeshData.md)). For details, see [Mesh.SetVertexBufferParams](Mesh.SetVertexBufferParams.md).  
  
After you have set the vertex buffer parameters, you can write the vertices into the array returned by [Mesh.MeshData.GetVertexData](Mesh.MeshData.GetVertexData.md).
If you call this method on a read-only `MeshData`, Unity throws an exception.  
  
For details on how to specify a mesh attribute layout, refer to [VertexAttributeDescriptor](Rendering.VertexAttributeDescriptor.md).
