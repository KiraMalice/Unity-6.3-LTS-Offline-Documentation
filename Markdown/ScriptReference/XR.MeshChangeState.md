---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.MeshChangeState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.MeshChangeState.html"
source_sha256: c12ce28075c64eb6534ab2b48ed191ffd77644a01e0a431e03f05a45557061d6
---

# MeshChangeState

enumeration

## Declaration

```csharp

```

### Description

The state of a tracked mesh since the last query.

This enum is used by [MeshInfo](XR.MeshInfo.md) to indicate which meshes have been added, updated, or removed.  
  
 Additional resources: [XRMeshSubsystem.TryGetMeshInfos](XR.XRMeshSubsystem.TryGetMeshInfos.md)

### Properties

| Property | Description |
| --- | --- |
| [Added](XR.MeshChangeState.Added.md) | The mesh has been added since the last call to XRMeshSubsystem.TryGetMeshInfos. |
| [Updated](XR.MeshChangeState.Updated.md) | The mesh has been updated since the last call to XRMeshSubsystem.TryGetMeshInfos. |
| [Removed](XR.MeshChangeState.Removed.md) | The mesh has been removed since the last call to XRMeshSubsystem.TryGetMeshInfos. |
| [Unchanged](XR.MeshChangeState.Unchanged.md) | The mesh has not changed since the last call to XRMeshSubsystem.TryGetMeshInfos. |
