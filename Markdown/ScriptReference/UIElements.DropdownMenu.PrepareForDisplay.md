---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DropdownMenu.PrepareForDisplay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DropdownMenu.PrepareForDisplay.html"
source_sha256: 308bd7df7818c64c53c4eee301a653f2381d8b896d98110a114961f6bda32a7a
---

# [DropdownMenu](UIElements.DropdownMenu.md).PrepareForDisplay

## Declaration

```csharp
public void PrepareForDisplay(UIElements.EventBase e);
```

### Parameters

| Parameter | Description |
| --- | --- |
| e | The source event. |

### Description

Gets the status of all items by calling their status callback and removes the excess separators.

Called before the menu is displayed.
