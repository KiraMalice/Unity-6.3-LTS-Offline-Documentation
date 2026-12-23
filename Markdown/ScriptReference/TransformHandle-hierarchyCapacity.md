---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle-hierarchyCapacity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle-hierarchyCapacity.html"
source_sha256: 74207cad1e9cfe71604e6a7395a89a35b116b5822ca77c7c5b9f5f31105c4bf3
---

# [TransformHandle](TransformHandle.md).hierarchyCapacity

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public int hierarchyCapacity;
```

### Description

The transform capacity of the transform's hierarchy data structure.

Unity internally represents each transform hierarchy, i.e. a root and all it's deep children, with its own packed data structure. This data structure is resized when the number of transforms in it exceeds its capacity.  
  
Setting the capacity to a value slightly larger than the maximum expected size can reduce memory usage and improve performance of [TransformHandle.SetParent](TransformHandle.SetParent.md) and [Object.Destroy](Object.Destroy.md) for very large hierarchies.  
  
Additional resources: [TransformHandle.hierarchyCount](TransformHandle-hierarchyCount.md).
