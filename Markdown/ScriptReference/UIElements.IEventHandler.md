---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IEventHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IEventHandler.html"
source_sha256: 2cf3adcb420ad64f2c3a7e61cbfa667b3d217ce65fd58d222769b7d0847da95e
---

# IEventHandler

interface in
UnityEngine.UIElements

## Declaration

```csharp

```

### Description

Interface for class capable of handling events.

### Public Methods

| Method | Description |
| --- | --- |
| [HandleEvent](UIElements.IEventHandler.HandleEvent.md) | Handles an event according to its propagation phase and current target, by executing the element's default action or callbacks associated with the event. |
| [HasBubbleUpHandlers](UIElements.IEventHandler.HasBubbleUpHandlers.md) | Returns true if event handlers for the event propagation BubbleUp phase, have been attached to this object. |
| [HasTrickleDownHandlers](UIElements.IEventHandler.HasTrickleDownHandlers.md) | Returns true if event handlers, for the event propagation TrickleDown phase, are attached to this object. |
| [SendEvent](UIElements.IEventHandler.SendEvent.md) | Sends an event to the event handler. |
