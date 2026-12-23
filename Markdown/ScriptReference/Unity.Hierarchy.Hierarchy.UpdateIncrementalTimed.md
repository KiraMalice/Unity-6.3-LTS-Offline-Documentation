---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.Hierarchy.UpdateIncrementalTimed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.Hierarchy.UpdateIncrementalTimed.html"
source_sha256: eb1ffb2227979badbea0e1c15d2868e9588cde79cb3f768485fe285493b81d51
---

# [Hierarchy](Unity.Hierarchy.Hierarchy.md).UpdateIncrementalTimed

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

Updates the hierarchy incrementally, executing pending changes in the command list until a time limit is reached.
