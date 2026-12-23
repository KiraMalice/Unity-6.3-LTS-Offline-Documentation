---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IEventHandler.HandleEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IEventHandler.HandleEvent.html"
source_sha256: 63774b4f31fd76de34cdb5eb74c5b3f0575b58724c19e819b6401c88f1524a37
---

# [IEventHandler](UIElements.IEventHandler.md).HandleEvent

## Declaration

```csharp
public void HandleEvent(UIElements.EventBase evt);
```

### Parameters

| Parameter | Description |
| --- | --- |
| evt | The event to handle. |

### Description

Handles an event according to its propagation phase and current target, by executing the element's
default action or callbacks associated with the event.

The [EventDispatcher](UIElements.EventDispatcher.md) might invoke this method multiple times for the same event: once for each
propagation phase and each target along the event's propagation path if it has matching callbacks or
overrides default actions for the event.  
  
 **Note:** Do not use this method to intercept all events whose propagation path includes this element. There is no
guarantee that it will or will not be invoked for a propagation phase or target along the propagation path
if that target has no callbacks for the event and has no default action override that can receive the event.
  
  
Additional resources: [CallbackEventHandler.RegisterCallback](UIElements.CallbackEventHandler.RegisterCallback.md), [CallbackEventHandler.HandleEventBubbleUp](UIElements.CallbackEventHandler.HandleEventBubbleUp.md)
