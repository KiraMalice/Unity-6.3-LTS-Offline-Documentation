---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshLinkInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshLinkInstance.html"
source_sha256: 840b101d5fb89852b419b035491f45ae8980dee1dc5e4a0bf8c55786d8677d7e
---

# NavMeshLinkInstance

struct in
UnityEngine.AI

/

Implemented in:[UnityEngine.AIModule](UnityEngine.AIModule.md)

## Declaration

```csharp

```

### Description

Represents a link available for pathfinding.

You obtain a valid object when you call [NavMesh.AddLink](AI.NavMesh.AddLink.md) to create one specific link in the navigation system. Conversely, you need to pass it into [NavMesh.RemoveLink](AI.NavMesh.RemoveLink.md) to remove that instance of the link from the system. Use this object to check or modify the state of the link instance by calling the following methods: [NavMesh.IsLinkValid](AI.NavMesh.IsLinkValid.md), [NavMesh.IsLinkOccupied](AI.NavMesh.IsLinkOccupied.md), [NavMesh.IsLinkActive](AI.NavMesh.IsLinkActive.md), [NavMesh.SetLinkActive](AI.NavMesh.SetLinkActive.md), [NavMesh.GetLinkOwner](AI.NavMesh.GetLinkOwner.md) and [NavMesh.SetLinkOwner](AI.NavMesh.SetLinkOwner.md).  
  
Empty objects created when you instantiate this struct do not represent any link that exists in the navigation system. The [NavMesh.IsLinkValid](AI.NavMesh.IsLinkValid.md) and [NavMesh.IsLinkActive](AI.NavMesh.IsLinkActive.md) methods return a value of `false` for objects created in this manner.
