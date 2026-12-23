---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.Item.SetPriority.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.Item.SetPriority.html"
source_sha256: 06e13e3d7f01287706f31ad492aef25b478dd531224f2b18339d0ee7947edca2
---

# [Progress.Item](Progress.Item.md).SetPriority

## Declaration

```csharp
public void SetPriority(int priority);
```

## Declaration

```csharp
public void SetPriority(Progress.Priority priority);
```

### Parameters

| Parameter | Description |
| --- | --- |
| priority | The priority. |

### Description

Sets the progress indicator's priority.

Progress indicators are sorted by priority, from highest to lowest. Priorities also determine the visual behavior of progress indicators (see [Priority](Progress.Priority.md)).  
  
Additional resources: [Progress.Item.priority](Progress.Item-priority.md), [Progress.SetPriority](Progress.SetPriority.md), [Progress.GetPriority](Progress.GetPriority.md).
