---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyCommandList.ExecuteIncrementalTimed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyCommandList.ExecuteIncrementalTimed.html"
source_sha256: c1e16b0f5c7783b4c2ede2e67ba29eddf969cc7f63538e01162144869ca83c9f
---

# [HierarchyCommandList](Unity.Hierarchy.HierarchyCommandList.md).ExecuteIncrementalTimed

## Declaration

```csharp
public bool ExecuteIncrementalTimed(double milliseconds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| milliseconds | The time limit in milliseconds. |

### Returns

**bool**
`true` if additional invocations are needed to complete the execution, `false` otherwise.

### Description

Executes commands from the hierarchy command list until a time limit is reached.
