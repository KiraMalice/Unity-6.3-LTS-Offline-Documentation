---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TrickleDown.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TrickleDown.html"
source_sha256: 3a58cef0c62a6ecc33335b09330c31e626261d8da3d8873a546bd1160139ce70
---

# TrickleDown

enumeration

## Declaration

```csharp

```

### Description

Use this enum to specify during which propagation phase the event handler is executed.

Additional resources: [PropagationPhase](UIElements.PropagationPhase.md), CallbackEventHandler.RegisterCallback\_1

### Properties

| Property | Description |
| --- | --- |
| [NoTrickleDown](UIElements.TrickleDown.NoTrickleDown.md) | Execute the event handler during the BubbleUp propagation phase if the event bubbles and the element is a parent of the event's target, or if the callback is registered directly on the event's target. |
| [TrickleDown](UIElements.TrickleDown.TrickleDown.md) | Execute the event handler during the TrickleDown propagation phase if the event tricklesDown and the element is a parent of the event's target, or if the callback is registered directly on the event's target. |
