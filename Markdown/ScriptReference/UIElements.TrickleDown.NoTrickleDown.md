---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TrickleDown.NoTrickleDown.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TrickleDown.NoTrickleDown.html"
source_sha256: 6f0298cd25a2710d10eea347700b804960908b1389fef75808544bac0d873966
---

# [TrickleDown](UIElements.TrickleDown.md).NoTrickleDown

## Declaration

```csharp

```

### Description

Execute the event handler during the BubbleUp propagation phase
if the event bubbles and the element is a parent of the event's target,
or if the callback is registered directly on the event's target.

Handlers that use [TrickleDown.TrickleDown](UIElements.TrickleDown.TrickleDown.md) are executed before those that
use [TrickleDown.NoTrickleDown](UIElements.TrickleDown.NoTrickleDown.md).
  
  
Additional resources: [EventBase.bubbles](UIElements.EventBase-bubbles.md), [PropagationPhase.BubbleUp](UIElements.PropagationPhase.BubbleUp.md)
