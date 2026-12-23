---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData.SetSubMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData.SetSubMesh.html"
source_sha256: c16e93422a83acb5080ef7cfd3ddd20eeea60838d0b3919c6e3b462f7cbf9bb4
---

# [Mesh.MeshData](Mesh.MeshData.md).SetSubMesh

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void SetSubMesh(int index,
Rendering.SubMeshDescriptor desc,
Rendering.MeshUpdateFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the sub-mesh to set data for. See [subMeshCount](Mesh.MeshData-subMeshCount.md). If you specify an out of range index, Unity throws an exception. |
| desc | Sub-mesh data. |
| flags | Flags controlling the function behavior. See [MeshUpdateFlags](Rendering.MeshUpdateFlags.md). |

### Description

Sets the data for a sub-mesh of the Mesh that Unity creates from the `MeshData`.

See [Mesh.SetSubMesh](Mesh.SetSubMesh.md) for more information on setting sub-mesh data.
If you call this method on a read-only `MeshData`, Unity throws an exception.
