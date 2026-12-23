---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.EventBase.StopImmediatePropagation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.EventBase.StopImmediatePropagation.html"
source_sha256: d845a6a16cb2630d7d76f6b7dc36cd24d8b9af76f69930e9e53c8baa2fc8b943
---

# [EventBase](UIElements.EventBase.md).StopImmediatePropagation

## Declaration

```csharp
public void StopImmediatePropagation();
```

### Description

Stops the propagation of the event to other targets, and
prevents other subscribers to the event on this target to receive the event.

The event is not sent to other elements along the propagation path.
If the propagation is in the [PropagationPhase.TrickleDown](UIElements.PropagationPhase.TrickleDown.md) phase,
this prevents event handlers from executing on children of the [EventBase.currentTarget](UIElements.EventBase-currentTarget.md),
including on the event's [EventBase.target](UIElements.EventBase-target.md) itself, and prevents all event handlers using the
[TrickleDown.NoTrickleDown](UIElements.TrickleDown.NoTrickleDown.md) option from executing
(see [CallbackEventHandler.RegisterCallback](UIElements.CallbackEventHandler.RegisterCallback.md)).
If the propagation is in the [PropagationPhase.BubbleUp](UIElements.PropagationPhase.BubbleUp.md) phase,
this prevents event handlers from executing on parents of the [EventBase.currentTarget](UIElements.EventBase-currentTarget.md).  
  
 This method has the same effect as [EventBase.StopPropagation](UIElements.EventBase.StopPropagation.md)
except on execution of other event handlers on the [EventBase.currentTarget](UIElements.EventBase-currentTarget.md).  
  
 Calling this method does not prevent some internal actions to be processed,
such as an element getting focused as a result of a [PointerDownEvent](UIElements.PointerDownEvent.md).  
  
 Refer to the [Dispatch events](../Manual/UIE-Events-Dispatching.md) manual page for more information and examples.
  
  
Additional resources: [EventBase.StopPropagation](UIElements.EventBase.StopPropagation.md)
