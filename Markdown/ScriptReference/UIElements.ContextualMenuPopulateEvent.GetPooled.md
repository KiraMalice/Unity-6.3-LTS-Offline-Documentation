---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ContextualMenuPopulateEvent.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ContextualMenuPopulateEvent.GetPooled.html"
source_sha256: 59dc977466fd0ca7bda634a784fbfaf26c15f5fcea75372cb9ad750bd366d6c1
---

# [ContextualMenuPopulateEvent](UIElements.ContextualMenuPopulateEvent.md).GetPooled

## Declaration

```csharp
public static UIElements.ContextualMenuPopulateEvent GetPooled(UIElements.EventBase triggerEvent,
UIElements.DropdownMenu menu,
UIElements.IEventHandler target,
UIElements.ContextualMenuManager menuManager);
```

### Parameters

| Parameter | Description |
| --- | --- |
| triggerEvent | The event that triggered the display of the contextual menu. |
| menu | The menu to populate. |
| target | The element that triggered the display of the contextual menu. |
| menuManager | The menu manager that displays the menu. |

### Returns

**ContextualMenuPopulateEvent**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
