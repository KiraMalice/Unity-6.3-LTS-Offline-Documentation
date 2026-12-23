---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.MeshGenerationOptions.ConsumeTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.MeshGenerationOptions.ConsumeTransform.html"
source_sha256: 1a95bcc64b29b1730c1b72810494faad3e1f703e59db44faae3b55c8492af2ca
---

# [MeshGenerationOptions](XR.MeshGenerationOptions.md).ConsumeTransform

## Declaration

```csharp

```

### Description

Indicates you plan to consume the resulting mesh's transform.

Used by [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md) when the mesh provider supplies a transform. If `MeshGenerationOptions` has this value, Unity does not apply the supplied transform to the vertices. Otherwise, Unity applies the supplied transform to the vertices of the mesh, and rebakes the physics mesh.  
  
 Additional resources: [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md), [MeshGenerationResult](XR.MeshGenerationResult.md)
