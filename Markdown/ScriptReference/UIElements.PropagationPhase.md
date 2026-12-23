---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PropagationPhase.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PropagationPhase.html"
source_sha256: d7264a6afdd7fc457f8cfc63e294bd9ee538188e0ab08cecf3806cb2038ce750
---

# PropagationPhase

enumeration

## Declaration

```csharp

```

### Description

The propagation phases of an event.

When an element receives an event, the event propagates from the panel's root element to the target element.  
  
 In the TrickleDown phase, the event is sent from the panel's root element to the target element.  
  
 In the BubbleUp phase, the event is sent from the target element back to the panel's root element.  
  
 Refer to the [Dispatch events](../Manual/UIE-Events-Dispatching.md) manual page for more information and examples.

### Properties

| Property | Description |
| --- | --- |
| [None](UIElements.PropagationPhase.None.md) | The event is not propagated. |
| [TrickleDown](UIElements.PropagationPhase.TrickleDown.md) | The event is sent from the panel's root element to the target element. |
| [BubbleUp](UIElements.PropagationPhase.BubbleUp.md) | The event is sent from the target element back to the panel's root element. |
