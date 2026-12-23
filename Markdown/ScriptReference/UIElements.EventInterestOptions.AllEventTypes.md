---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.EventInterestOptions.AllEventTypes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.EventInterestOptions.AllEventTypes.html"
source_sha256: 3752349963ea4ee7ea322105c3e14d77578f6ac69853ebe72d4c4d3aca15e559
---

# [EventInterestOptions](UIElements.EventInterestOptions.md).AllEventTypes

## Declaration

```csharp

```

### Description

Use the [EventInterestOptions.AllEventTypes](UIElements.EventInterestOptions.AllEventTypes.md) option when the method with an
[EventInterestAttribute](UIElements.EventInterestAttribute.md) doesn't have a specific filter for the event types it uses, or wants
to receive all possible event types.
For example, a class that overrides [CallbackEventHandler.HandleEventBubbleUp](UIElements.CallbackEventHandler.HandleEventBubbleUp.md) and logs
a message every time an event of any kind is received would require this option.
