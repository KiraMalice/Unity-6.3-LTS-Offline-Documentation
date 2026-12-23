---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IVisualElementScheduledItem.StartingIn.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IVisualElementScheduledItem.StartingIn.html"
source_sha256: b9b899b8e8a62d28b0792825dc95bdbe846d339f233773d61e49b8b8d9fcf480
---

# [IVisualElementScheduledItem](UIElements.IVisualElementScheduledItem.md).StartingIn

## Declaration

```csharp
public UIElements.IVisualElementScheduledItem StartingIn(long delayMs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| delayMs | The minimum number of milliseconds after activation where this item's action will be executed. |

### Returns

**IVisualElementScheduledItem**
This ScheduledItem.

### Description

Adds a delay to the first invokation.
