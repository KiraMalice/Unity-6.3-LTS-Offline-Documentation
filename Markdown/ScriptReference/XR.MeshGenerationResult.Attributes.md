---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.MeshGenerationResult.Attributes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.MeshGenerationResult.Attributes.html"
source_sha256: 6717b528d468f48da4e41ed19db756bbe237f89d4e7fc48d4a932afa2c821a71
---

# [MeshGenerationResult](XR.MeshGenerationResult.md).Attributes

## Declaration

```csharp
public XR.MeshVertexAttributes Attributes;
```

### Description

The [MeshVertexAttributes](XR.MeshVertexAttributes.md) that were written to the [MeshGenerationResult.Mesh](XR.MeshGenerationResult.Mesh.md).

The vertex attributes will be the intersection of those requested by the caller of [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md) and what the subsystem's mesh provider is able to supply. For example, if you request vertex tangents, but the mesh provider cannot supply them, then [MeshGenerationResult.Attributes](XR.MeshGenerationResult.Attributes.md) will not include tangents.  
  
 Additional resources: [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md)
