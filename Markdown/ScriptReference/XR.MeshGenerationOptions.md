---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.MeshGenerationOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.MeshGenerationOptions.html"
source_sha256: c0a6b15c1bf500b9a0aeed56ced51d0b7c065a04d608686c8895a09cd22f44c0
---

# MeshGenerationOptions

enumeration

## Declaration

```csharp

```

### Description

Options for generating meshes.

Use this enum with [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md) to tell Unity how to handle data from the mesh provider.  
  
 The mesh provider can supply a transform along with the mesh data. When this happens, the value of `MeshGenerationOptions` determines what Unity does with the supplied transform. If `ConsumeTransform` is set, Unity ignores the supplied transform. Otherwise, Unity applies the supplied transform to the vertices of the mesh, and rebakes the physics mesh. These transformation and rebaking operations can be CPU-intensive; if you do not need to perform these operations, you should set `ConsumeTransform`.  
  
 If the mesh provider does not supply a transform, the value of `MeshGenerationOptions` has no effect.  
  
 Additional resources: [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md), [MeshGenerationResult](XR.MeshGenerationResult.md)

### Properties

| Property | Description |
| --- | --- |
| [None](XR.MeshGenerationOptions.None.md) | No options are specified. |
| [ConsumeTransform](XR.MeshGenerationOptions.ConsumeTransform.md) | Indicates you plan to consume the resulting mesh's transform. |
