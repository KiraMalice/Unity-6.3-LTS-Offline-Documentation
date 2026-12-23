---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.EventInterestOptions.Inherit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.EventInterestOptions.Inherit.html"
source_sha256: f1be95e9db6b2984255369117f484ea010c420ca80fec39c5fc45f6762818c9c
---

# [EventInterestOptions](UIElements.EventInterestOptions.md).Inherit

## Declaration

```csharp

```

### Description

Use the Inherit option when only the events needed by the base
class are required.
For example, a class that overrides the [CallbackEventHandler.HandleEventBubbleUp](UIElements.CallbackEventHandler.HandleEventBubbleUp.md)
method and checks if an enabled flag is active before calling its base.ExecuteDefaultActionAtTarget method
would use this option.
