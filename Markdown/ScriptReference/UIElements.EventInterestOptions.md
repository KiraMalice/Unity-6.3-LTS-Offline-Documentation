---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.EventInterestOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.EventInterestOptions.html"
source_sha256: b821d6fcdb88351ad27e1716e4c46dbe580c5c7dd0080e67329fcbf04bfc6d8b
---

# EventInterestOptions

enumeration

## Declaration

```csharp

```

### Description

Options used as arguments for EventInterestAttribute when the affected method treats events in a general,
non type-specific manner.

### Properties

| Property | Description |
| --- | --- |
| [Inherit](UIElements.EventInterestOptions.Inherit.md) | Use the Inherit option when only the events needed by the base class are required. For example, a class that overrides the CallbackEventHandler.HandleEventBubbleUp method and checks if an enabled flag is active before calling its base.ExecuteDefaultActionAtTarget method would use this option. |
| [AllEventTypes](UIElements.EventInterestOptions.AllEventTypes.md) | Use the EventInterestOptions.AllEventTypes option when the method with an EventInterestAttribute doesn't have a specific filter for the event types it uses, or wants to receive all possible event types. For example, a class that overrides CallbackEventHandler.HandleEventBubbleUp and logs a message every time an event of any kind is received would require this option. |
