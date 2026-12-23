---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh.IsLinkActive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh.IsLinkActive.html"
source_sha256: 27cdf833483bf1163b76701ad78edfcdbb3e73d4b13a04db9812a811bec57c75
---

# [NavMesh](AI.NavMesh.md).IsLinkActive

## Declaration

```csharp
public static bool IsLinkActive(AI.NavMeshLinkInstance handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The link instance whose state to query. |

### Returns

**bool**
True if agents can plan paths through, and traverse, this instance of the link, otherwise false.

### Description

Determines whether the instance of the link can be used to [calculate](AI.NavMesh.CalculatePath.md) paths, and if NavMesh agents can move over it.

Use this method to determine if paths for the assigned [agent type](AI.NavMeshLinkData-agentTypeID.md) can traverse this link or not.  
A link instance is active by default regardless of whether the ends connect to NavMesh surfaces or not. To change the link's state, call [SetLinkActive](AI.NavMesh.SetLinkActive.md). After you [remove](AI.NavMesh.RemoveLink.md) the link from the running navigation system this method always returns `false`.  
  
This method is available as of 2023.2.  
  
Additional resources: [SetLinkActive](AI.NavMesh.SetLinkActive.md).
