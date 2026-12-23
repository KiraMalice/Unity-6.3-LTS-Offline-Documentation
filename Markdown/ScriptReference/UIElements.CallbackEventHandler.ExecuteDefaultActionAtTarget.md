---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.CallbackEventHandler.ExecuteDefaultActionAtTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.CallbackEventHandler.ExecuteDefaultActionAtTarget.html"
source_sha256: 0f6db31d4c86785b05738c213d647da4bb2e610a2d3e930f11bce56a11e3fc02
---

**Method group is Obsolete**

# [CallbackEventHandler](UIElements.CallbackEventHandler.md).ExecuteDefaultActionAtTarget

## Declaration

```csharp
Obsolete 


protected void ExecuteDefaultActionAtTarget(UIElements.EventBase evt);
```

### Parameters

| Parameter | Description |
| --- | --- |
| evt | The event instance. |

### Description

Executes logic after the callbacks registered on each element in the BubbleUp phase have been executed,
unless the event propagation is stopped by one of the callbacks.
EventBase\_1.PreventDefault.

This method is designed to be overriden by subclasses. Use it to implement event handling without
registering callbacks, which guarantees precedences of callbacks registered by users of the subclass.  
  
 Use [EventInterestAttribute](UIElements.EventInterestAttribute.md) on this method to specify a range of event types that this
method needs to receive. Events that don't fall into the specified types might not be sent to this method.  
  
 This method is obsolete. Use [CallbackEventHandler.HandleEventBubbleUp](UIElements.CallbackEventHandler.HandleEventBubbleUp.md) and
[CallbackEventHandler.HandleEventTrickleDown](UIElements.CallbackEventHandler.HandleEventTrickleDown.md) to handle events on an element without
registering callbacks.
Note that you might need to add a check if only the event's target processes it.  
  
 Also, the execution order or ExecuteDefaultAction-type and HandleEvent-type methods might differ when
compared to other registered callbacks:

- `ExecuteDefaultAction` and `ExecuteDefaultActionAtTarget` are executed during the obsolete `DefaultAction` and `DefaultActionAtTarget` propagation phases.
- `HandleEventTrickleDown` and `HandleEventBubbleUp` are executed during the `TrickleDown` and `BubbleUp` propagation phases.
- Registered callbacks are executed during the `TrickleDown` and `BubbleUp` propagation phases.

Additional resources: [CallbackEventHandler.HandleEventBubbleUp](UIElements.CallbackEventHandler.HandleEventBubbleUp.md), [CallbackEventHandler.HandleEventTrickleDown](UIElements.CallbackEventHandler.HandleEventTrickleDown.md), [PropagationPhase](UIElements.PropagationPhase.md)

```csharp
using UnityEngine;
using UnityEngine.UIElements;

public class HandleEventExample : VisualElement
{
    // This method is obsolete! Use HandleEventTrickleDown instead and add the "at target" check.
    // Note that this may impact the execution order between the content of this method and other callbacks
    // on parent or child elements. It's recommended not to mix ExecuteDefaultAction and HandleEvent methods.
    protected override void ExecuteDefaultActionAtTarget(EventBase evt)
    {
        Debug.Log("Received event " + evt + ", at target, before bubble up on parents.");
        DoSomethingEarlyOnTarget();
    }

    // This method is obsolete! Use HandleEventBubbleUp instead and add the "at target" check.
    // Note that this may impact the execution order between the content of this method and other callbacks
    // on parent or child elements. It's recommended not to mix ExecuteDefaultAction and HandleEvent methods.
    protected override void ExecuteDefaultAction(EventBase evt)
    {
        Debug.Log("Received event " + evt + ", at target, after bubble up on parents.");
        DoSomethingLateOnTarget();
    }

    // This is the recommended method to use. Note that you can also handle events on the element if it's not the target.
    protected override void HandleEventTrickleDown(EventBase evt)
    {
        Debug.Log("Received event " + evt + " before trickle down on children.");

        if (evt.target == this)
        {
            Debug.Log("Received event " + evt + ", at target, before trickle down on children.");
            DoSomethingEarlyOnTarget();
        }
    }

    // The recommended way to go. Note that you can also handle events on the element if it's not the target.
    protected override void HandleEventBubbleUp(EventBase evt)
    {
        Debug.Log("Received event " + evt + " before bubble up on parents.");

        if (evt.target == this)
        {
            Debug.Log("Received event " + evt + ", at target, before bubble up on parents.");
            DoSomethingLateOnTarget();
        }
    }

    private void DoSomethingEarlyOnTarget() { }
    private void DoSomethingLateOnTarget() { }
}
```
