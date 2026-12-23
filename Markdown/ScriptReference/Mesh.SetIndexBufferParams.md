---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.SetIndexBufferParams.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.SetIndexBufferParams.html"
source_sha256: c8a267d0bbcb5b8b19dc03b52737b4a729a5c9e730078b51658b22badc56306e
---

# [Mesh](Mesh.md).SetIndexBufferParams

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void SetIndexBufferParams(int indexCount,
Rendering.IndexFormat format);
```

### Parameters

| Parameter | Description |
| --- | --- |
| indexCount | Size of index buffer. |
| format | Format of the indices. |

### Description

Sets the index buffer size and format.

Note: This method is designed for advanced users aiming for maximum performance because it operates on the underlying mesh data structures that primarily work on raw index buffers, vertex buffers and mesh subset data. Using this method, Unity performs very little data validation, so you must ensure your data is valid.  
  
In particular, you must ensure that the index buffer does not contain out-of-bounds indices, and that the sub-mesh index range and bounds are
updated via [SetSubMesh](Mesh.SetSubMesh.md).  
  
For information about the difference between the simpler and more advanced methods of assigning data to a Mesh from script, see the notes on the [Mesh](Mesh.md) page.  
  
General usage pattern is:

```csharp
var mesh = new Mesh();

// setup vertex buffer data
mesh.vertices = ...;

// set index buffer
mesh.SetIndexBufferParams(...);
mesh.SetIndexBufferData(...);

// setup information about mesh subsets
mesh.subMeshCount = ...;
mesh.SetSubMesh(index, ...);
```

When you change the index buffer size or format, the [subMeshCount](Mesh-subMeshCount.md) reverts to one,
and the index buffer data is uninitialized. To set values, use [SetIndexBufferData](Mesh.SetIndexBufferData.md).  
  
Note that changing [subMeshCount](Mesh-subMeshCount.md) to a smaller value than it was previously resizes the index buffer to be smaller. The new index buffer size is set to [SubMeshDescriptor.indexStart](Rendering.SubMeshDescriptor-indexStart.md) of the first removed sub-mesh.  
  
If the index buffer size exceeds the maximum buffer size that the device supports, the method raises an exception. For more information, see [SystemInfo.maxGraphicsBufferSize](SystemInfo-maxGraphicsBufferSize.md).  
  
Additional resources: [SetIndexBufferData](Mesh.SetIndexBufferData.md), [subMeshCount](Mesh-subMeshCount.md), [SetSubMesh](Mesh.SetSubMesh.md), [SetSubMeshes](Mesh.SetSubMeshes.md).
