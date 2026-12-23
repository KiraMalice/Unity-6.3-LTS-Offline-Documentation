---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshLinkInstance-owner.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshLinkInstance-owner.html"
source_sha256: ab157cd52da02c1bb1c83722551bec873501acbb85d8c52bccfa699d33071251
---

**Method group is Obsolete**

# [NavMeshLinkInstance](AI.NavMeshLinkInstance.md).owner

## Declaration

```csharp
Obsolete 

public Object owner;
```

### Description

Get or set the owning Object.

If the instance is not valid, setting the owner has no effect and getting it returns null.  
Use this property to reference the component that created the link, or more generally, any object that contains useful information about this specific link active in the navigation system. The owner is null for any new link instance created with [NavMesh.AddLink](AI.NavMesh.AddLink.md). You can, at any time, assign any Object to this property and retrieve that reference later.   
When the link instance is [removed](NavMeshLinkInstance.Remove.md) the owner property returns null once again.  
  
Additional resources: [OffMeshLinkData.owner](AI.OffMeshLinkData-owner.md), [NavMesh.GetLinkOwner](AI.NavMesh.GetLinkOwner.md), [NavMesh.SetLinkOwner](AI.NavMesh.SetLinkOwner.md).
