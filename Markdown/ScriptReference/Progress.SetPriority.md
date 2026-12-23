---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.SetPriority.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.SetPriority.html"
source_sha256: d1fa88815eea5393237351c081f87b2d54dea44bb8a0641c6f3399d0918ee939
---

# [Progress](Progress.md).SetPriority

## Declaration

```csharp
public static void SetPriority(int id,
int priority);
```

## Declaration

```csharp
public static void SetPriority(int id,
Progress.Priority priority);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The progress indicator's unique ID. |
| priority | The priority. |

### Description

Sets a progress indicator's priority.

Progress indicators are sorted by priority, from highest to lowest. Priorities also determine the visual behavior of progress indicators (see [Priority](Progress.Priority.md)).  
  
Additional resources: [Progress.GetPriority](Progress.GetPriority.md), [Progress.Item.priority](Progress.Item-priority.md), [Progress.Item.SetPriority](Progress.Item.SetPriority.md).
