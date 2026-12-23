---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.MeshUpdateFlags.DontValidateIndices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.MeshUpdateFlags.DontValidateIndices.html"
source_sha256: 9206759dfefc90834ebbc0140e865432c3b36da4a4ae1028557781768d60165d
---

# [MeshUpdateFlags](Rendering.MeshUpdateFlags.md).DontValidateIndices

## Declaration

```csharp

```

### Description

Indicates that Unity should not check index values when you use [Mesh.SetIndexBufferData](Mesh.SetIndexBufferData.md) to modify a Mesh's data.

When you use [Mesh.SetIndexBufferData](Mesh.SetIndexBufferData.md) to modify a Mesh's data, Unity's default behaviour is to validate the indices array that you supplied, to check for out-of-bounds index values. Unity throws an exception if it finds any.  
  
 You can make Unity skip these checks by using the `MeshUpdateFlags.DontValidateIndices` flag. This can be beneficial to performance, however if you use this flag you must make sure that you pass valid data to the Mesh.  
  
Additional resources: [Mesh.SetIndexBufferData](Mesh.SetIndexBufferData.md).
