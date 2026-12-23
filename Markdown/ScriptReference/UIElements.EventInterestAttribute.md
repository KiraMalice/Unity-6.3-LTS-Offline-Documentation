---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.EventInterestAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.EventInterestAttribute.html"
source_sha256: 63de95f50ed3233d002424e832a8d7bd9fde1150492bc51c07f104d0b0b60ed3
---

# EventInterestAttribute

class in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Optional attribute on overrides of [CallbackEventHandler.HandleEventBubbleUp](UIElements.CallbackEventHandler.HandleEventBubbleUp.md)
and [CallbackEventHandler.HandleEventTrickleDown](UIElements.CallbackEventHandler.HandleEventTrickleDown.md).
Use this attribute to specify all the event types used by the method override.
The event dispatcher can then safely skip events not needed for this method
if they are identified internally as valid candidates for performance optimizations.

Only use this attribute for performance optimizations, not for filtering out
specific event types.
All event types specified in an [EventInterestAttribute](UIElements.EventInterestAttribute.md) on a HandleEvent method override
are guaranteed to be sent to that method.
However, event types not specified in any [EventInterestAttribute](UIElements.EventInterestAttribute.md) might still be sent
to that method under various conditions:

- A base class override uses it,
- The event is part of a group that includes at least one event of interest, or
- Event optimizations are not applied for any other reason.

If no [EventInterestAttribute](UIElements.EventInterestAttribute.md) is specified, UI Toolkit
assumes that the method doesn't have enough information on necessary event types, and
sends all incoming events to that method conservatively.
  
  
It is recommended to use the [EventInterestAttribute](UIElements.EventInterestAttribute.md) attribute because it allows
UI Toolkit to optimize performance by skipping unnecessary event-related calculations for methods
that don’t use the event.

### Constructors

| Constructor | Description |
| --- | --- |
| [EventInterestAttribute](UIElements.EventInterestAttribute-ctor.md) | Use this constructor when the affected method uses only specific event types that can easily be determined at compile time. Multiple EventInterestAttribute can be used on the same method to add more type interests. |
