---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.MeshGenerationStatus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.MeshGenerationStatus.html"
source_sha256: 702e68579784e6f4186fc654193f220b9d09159dc0c75bc45069932f0b261b5d
---

# MeshGenerationStatus

enumeration

## Declaration

```csharp

```

### Description

The status of a [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md).

[XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md) will always invoke the provided delegate when the generation completes. This enum contains information about whether the generation was successful, or if an error occurred.  
  
 Additional resources: [XRMeshSubsystem.GenerateMeshAsync](XR.XRMeshSubsystem.GenerateMeshAsync.md)

### Properties

| Property | Description |
| --- | --- |
| [Success](XR.MeshGenerationStatus.Success.md) | The mesh generation was successful. |
| [InvalidMeshId](XR.MeshGenerationStatus.InvalidMeshId.md) | The mesh generation failed because the mesh does not exist. |
| [GenerationAlreadyInProgress](XR.MeshGenerationStatus.GenerationAlreadyInProgress.md) | The XRMeshSubsystem was already generating the requested mesh. |
| [Canceled](XR.MeshGenerationStatus.Canceled.md) | The mesh generation was canceled. |
| [UnknownError](XR.MeshGenerationStatus.UnknownError.md) | The mesh generation failed for unknown reasons. |
