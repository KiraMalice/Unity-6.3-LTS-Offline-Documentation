---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IVisualElementScheduledItem.ForDuration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IVisualElementScheduledItem.ForDuration.html"
source_sha256: 47f18ef646fd9f6e315eba16e5d0ea06ab18abfe021ca9bac34e699faafbdb13
---

# [IVisualElementScheduledItem](UIElements.IVisualElementScheduledItem.md).ForDuration

## Declaration

```csharp
public UIElements.IVisualElementScheduledItem ForDuration(long durationMs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| durationMs | The total duration in milliseconds where this item will be active. |

### Returns

**IVisualElementScheduledItem**
This ScheduledItem.

### Description

After specified duration, the item will be automatically unscheduled.
