---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IVisualElementScheduledItem.Until.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IVisualElementScheduledItem.Until.html"
source_sha256: 2cc616b54e928300429dea3cb99333e7244ec29acc7db8b6408c5e0d76ed8d01
---

# [IVisualElementScheduledItem](UIElements.IVisualElementScheduledItem.md).Until

## Declaration

```csharp
public UIElements.IVisualElementScheduledItem Until(Func<bool> stopCondition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stopCondition | When condition returns true, the item will be unscheduled. |

### Returns

**IVisualElementScheduledItem**
This ScheduledItem.

### Description

Item will be unscheduled automatically when specified condition is met.
