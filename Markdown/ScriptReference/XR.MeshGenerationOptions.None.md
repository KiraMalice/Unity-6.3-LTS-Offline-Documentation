---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.MeshGenerationOptions.None.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.MeshGenerationOptions.None.html"
source_sha256: 70adb7895c680f0f1c0f8fd5e440ba72e8646525d3d53d9b7e6e9d45e47ab704
---

# [MeshGenerationOptions](XR.MeshGenerationOptions.md).None

## Declaration

```csharp

```

### Description

No options are specified.

Used by [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md). If the mesh provider supplies a transform and `MeshGenerationOptions` has this value, Unity applies the supplied transform to the vertices of the mesh, and rebakes the physics mesh. If you do not need to perform these operations, you should set [MeshGenerationOptions.ConsumeTransform](XR.MeshGenerationOptions.ConsumeTransform.md).  
  
 Additional resources: [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md), [MeshGenerationResult](XR.MeshGenerationResult.md)
