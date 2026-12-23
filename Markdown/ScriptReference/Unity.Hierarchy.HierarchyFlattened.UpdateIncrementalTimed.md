---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyFlattened.UpdateIncrementalTimed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyFlattened.UpdateIncrementalTimed.html"
source_sha256: 53ff334b90ca9cd7aec1d4eb64636e92f16d31a9707e6112d415a334b419fd20
---

# [HierarchyFlattened](Unity.Hierarchy.HierarchyFlattened.md).UpdateIncrementalTimed

## Declaration

```csharp
public bool UpdateIncrementalTimed(double milliseconds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| milliseconds | The time period in milliseconds. |

### Returns

**bool**
`true` if additional invocations are needed to complete the update, `false` otherwise.

### Description

Incrementally updates the flattened hierarchy until a time limit is reached.
