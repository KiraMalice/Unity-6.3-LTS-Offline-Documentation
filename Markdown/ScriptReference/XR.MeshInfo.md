---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.MeshInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.MeshInfo.html"
source_sha256: 0e53d00008d6f87702125a463578d6c2c7ef3b133323c488f68123833805714e
---

# MeshInfo

struct in
UnityEngine.XR

/

Implemented in:[UnityEngine.XRModule](UnityEngine.XRModule.md)

## Declaration

```csharp

```

### Description

Contains state information related to a tracked mesh.

This struct is used by the [XRMeshSubsystem](XR.XRMeshSubsystem.md) to determine which meshes have been added, updated, or removed.  
  
 Additional resources: [XRMeshSubsystem.TryGetMeshInfos](XR.XRMeshSubsystem.TryGetMeshInfos.md)

### Properties

| Property | Description |
| --- | --- |
| [ChangeState](XR.MeshInfo.ChangeState.md) | The change state (e.g., Added, Removed) of the tracked mesh. |
| [MeshId](XR.MeshInfo.MeshId.md) | The MeshId of the tracked mesh. |
| [PriorityHint](XR.MeshInfo.PriorityHint.md) | A hint that can be used to determine when this mesh should be processed. |
