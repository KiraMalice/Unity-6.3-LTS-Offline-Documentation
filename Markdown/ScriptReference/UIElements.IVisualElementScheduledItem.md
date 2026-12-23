---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IVisualElementScheduledItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IVisualElementScheduledItem.html"
source_sha256: 87dcbcaefe6bc3300738f92f5500b6a8e635392cc9d7dea2b4287028ff606110
---

# IVisualElementScheduledItem

interface in
UnityEngine.UIElements

## Declaration

```csharp

```

### Description

Represents a scheduled task created with a VisualElement's schedule interface.

### Properties

| Property | Description |
| --- | --- |
| [element](UIElements.IVisualElementScheduledItem-element.md) | Returns the VisualElement this object is associated with. |
| [isActive](UIElements.IVisualElementScheduledItem-isActive.md) | Will be true when this item is scheduled. Note that an item's callback will only be executed when it's VisualElement is attached to a panel. |

### Public Methods

| Method | Description |
| --- | --- |
| [Every](UIElements.IVisualElementScheduledItem.Every.md) | Repeats this action after a specified time. |
| [ExecuteLater](UIElements.IVisualElementScheduledItem.ExecuteLater.md) | Cancels any previously scheduled execution of this item and re-schedules the item. |
| [ForDuration](UIElements.IVisualElementScheduledItem.ForDuration.md) | After specified duration, the item will be automatically unscheduled. |
| [Pause](UIElements.IVisualElementScheduledItem.Pause.md) | Removes this item from its VisualElement's scheduler. |
| [Resume](UIElements.IVisualElementScheduledItem.Resume.md) | If not already active, will schedule this item on its VisualElement's scheduler. |
| [StartingIn](UIElements.IVisualElementScheduledItem.StartingIn.md) | Adds a delay to the first invokation. |
| [Until](UIElements.IVisualElementScheduledItem.Until.md) | Item will be unscheduled automatically when specified condition is met. |
