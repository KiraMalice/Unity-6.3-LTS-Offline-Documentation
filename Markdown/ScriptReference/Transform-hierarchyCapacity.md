---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform-hierarchyCapacity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform-hierarchyCapacity.html"
source_sha256: c260f8d14f3c8f560e41a027988dcc906a0cb07f23369b4a9d237bcbd2b150b4
---

# [Transform](Transform.md).hierarchyCapacity

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public int hierarchyCapacity;
```

### Description

The transform capacity of the transform's hierarchy data structure.

Unity internally represents each transform hierarchy, i.e. a root and all it's deep children, with its own packed data structure. This data structure is resized when the number of transforms in it exceeds its capacity.  
  
Setting the capacity to a value slightly larger than the maximum expected size can reduce memory usage and improve performance of [Transform.SetParent](Transform.SetParent.md) and [Object.Destroy](Object.Destroy.md) for very large hierarchies.  
  
Additional resources: [Transform.hierarchyCount](Transform-hierarchyCount.md).
