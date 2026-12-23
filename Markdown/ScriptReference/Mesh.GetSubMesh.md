---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetSubMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetSubMesh.html"
source_sha256: f88f180f13db96f0040f72470a56da27ee936d41eecb13db42a6e58baeb0da13
---

# [Mesh](Mesh.md).GetSubMesh

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public Rendering.SubMeshDescriptor GetSubMesh(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Sub-mesh index. See [subMeshCount](Mesh-subMeshCount.md). Out of range indices throw an exception. |

### Returns

**SubMeshDescriptor**
Sub-mesh data.

### Description

Get information about a sub-mesh of the Mesh.

Additional resources: [subMeshCount](Mesh-subMeshCount.md), [SetSubMesh](Mesh.SetSubMesh.md), [SubMeshDescriptor](Rendering.SubMeshDescriptor.md).
