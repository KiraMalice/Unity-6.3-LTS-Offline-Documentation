---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh.SetLinkOwner.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh.SetLinkOwner.html"
source_sha256: c8b33db76271d5e6d3182cc9e196dade0223e9643941eecd75a365b724340648
---

# [NavMesh](AI.NavMesh.md).SetLinkOwner

## Declaration

```csharp
public static void SetLinkOwner(AI.NavMeshLinkInstance handle,
Object owner);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The identifier of the link instance for which you assign an owner. |
| owner | An object that carries useful information in relation to the instance of the link. |

### Description

Associates an object with the instance of a link.

Call [GetLinkOwner](AI.NavMesh.GetLinkOwner.md) to retrieve a reference to the assigned object. The [OffMeshLinkData.owner](AI.OffMeshLinkData-owner.md) property obtained from the path of an agent also points to the object that has been assigned to the link.  
If the instance of the link is not valid, setting the owner has no effect and getting it returns null.  
  
Additional resources: [OffMeshLinkData.owner](AI.OffMeshLinkData-owner.md).
