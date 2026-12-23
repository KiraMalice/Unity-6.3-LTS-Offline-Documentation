---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderPickingArgs-renderObjectSet.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderPickingArgs-renderObjectSet.html"
source_sha256: 114e446f06c4c80003cc267569b4b482e3d3f922516f680f8edb4fe5a40588d3
---

# [RenderPickingArgs](RenderPickingArgs.md).renderObjectSet

## Declaration

```csharp
public IReadOnlyCollection<GameObject> renderObjectSet;
```

### Description

A set of GameObjects to check and determine what this callback is expected to render.

Depending on [renderPickingType](RenderPickingArgs-renderPickingType.md), the GameObjects in this set are expected to be either included or excluded from the picking rendering. Refer to [renderPickingType](RenderPickingArgs-renderPickingType.md).  
  
This set cannot be null, but it can be empty. Use [RenderObjectSetContains](RenderPickingArgs.RenderObjectSetContains.md) to query whether a GameObject is contained in the set.
