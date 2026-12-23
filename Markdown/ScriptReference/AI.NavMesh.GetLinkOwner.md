---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh.GetLinkOwner.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh.GetLinkOwner.html"
source_sha256: 74ffc57add2564a1984bb7616cf043acfd12692d5ca87ef1cf0dc80895010e09
---

# [NavMesh](AI.NavMesh.md).GetLinkOwner

## Declaration

```csharp
public static Object GetLinkOwner(AI.NavMeshLinkInstance handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The identifier of the link instance whose owner needs to be retrieved. |

### Returns

**Object**
The object that was passed into [SetLinkOwner](AI.NavMesh.SetLinkOwner.md) for the specified link instance.  
Returns `null` when no owner object has been assigned or when the link instance is not valid.

### Description

Gets the object, if any, that is associated with the link instance.

Use this method to obtain a reference to the component that created the link, or more generally, to any object that contains useful information about this specific link that is active in the navigation system. We refer to that object as the "owner". The owner is null for any new link instance created with [AddLink](AI.NavMesh.AddLink.md). Therefore you need to first call [SetLinkOwner](AI.NavMesh.SetLinkOwner.md) in order to retrieve the same object later. This "owner" is also referenced by the [OffMeshLinkData.owner](AI.OffMeshLinkData-owner.md) property when you query for the next link on a NavMesh agent's path.  
When the link instance is [removed](NavMeshLinkInstance.Remove.md) the owner property returns null once again.  
  
Additional resources: [OffMeshLinkData.owner](AI.OffMeshLinkData-owner.md).
