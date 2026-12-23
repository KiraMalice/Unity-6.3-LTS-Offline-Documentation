---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.OffMeshLinkData-owner.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.OffMeshLinkData-owner.html"
source_sha256: 6b9e9c686bd981450cdcbe575f8a9461928764739d6beccc11a178a7203909e2
---

# [OffMeshLinkData](AI.OffMeshLinkData.md).owner

## Declaration

```csharp
public Object owner;
```

### Description

Get the object used to create the NavMesh link represented by the data in this struct.

If the link has been instantiated by a call to [NavMesh.AddLink](AI.NavMesh.AddLink.md) then this property returns the object that might have been associated to that instance with a call to [NavMesh.SetLinkOwner](AI.NavMesh.SetLinkOwner.md). If that link instance has no owner assigned to it then this property returns null.  
If the link was instantiated by an OffMeshLink component then the owner returns a reference to that component.  
To effectively use this property in your scripts you need to determine the exact type of the returned object. To do that cast the object to the types that you use in your project to create NavMesh links.  
For automatically-generated Jump or Drop links, this property returns null.  
  
Additional resources: [NavMesh.SetLinkOwner](AI.NavMesh.SetLinkOwner.md).
