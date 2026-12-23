---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ContextualMenuManager.DisplayMenuIfEventMatches.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ContextualMenuManager.DisplayMenuIfEventMatches.html"
source_sha256: a22f8e5f8bc88a861975f2280e27710d6edb6dea36197d391729abd0a572930c
---

# [ContextualMenuManager](UIElements.ContextualMenuManager.md).DisplayMenuIfEventMatches

## Declaration

```csharp
public void DisplayMenuIfEventMatches(UIElements.EventBase evt,
UIElements.IEventHandler eventHandler);
```

### Parameters

| Parameter | Description |
| --- | --- |
| evt | The event to inspect. |
| eventHandler | The element for which the menu is displayed. |

### Description

Checks if the event triggers the display of the contextual menu. This method also displays the menu.

This is an abstract method. Each concrete implementation of the ContextualMenuManager defines the events that will display the menu.
