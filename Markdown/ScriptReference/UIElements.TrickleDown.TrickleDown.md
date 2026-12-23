---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TrickleDown.TrickleDown.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TrickleDown.TrickleDown.html"
source_sha256: 505c1ddc473a02a619b7af94e0470f093be5988d82d6fca588d80e1a8842a70c
---

# [TrickleDown](UIElements.TrickleDown.md).TrickleDown

## Declaration

```csharp

```

### Description

Execute the event handler during the TrickleDown propagation phase
if the event tricklesDown and the element is a parent of the event's target,
or if the callback is registered directly on the event's target.

Handlers that use [TrickleDown.TrickleDown](UIElements.TrickleDown.TrickleDown.md) are executed before those
that use [TrickleDown.NoTrickleDown](UIElements.TrickleDown.NoTrickleDown.md).
  
  
Additional resources: [EventBase.tricklesDown](UIElements.EventBase-tricklesDown.md), [PropagationPhase.TrickleDown](UIElements.PropagationPhase.TrickleDown.md)
