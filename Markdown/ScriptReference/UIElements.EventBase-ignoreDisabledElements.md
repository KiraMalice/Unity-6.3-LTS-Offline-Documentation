---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.EventBase-ignoreDisabledElements.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.EventBase-ignoreDisabledElements.html"
source_sha256: 0d1690580cc9c7c5c346c614ec272191bb779b87349dc6f26e551afacc724559
---

# [EventBase](UIElements.EventBase.md).ignoreDisabledElements

## Declaration

```csharp
public bool ignoreDisabledElements;
```

### Description

If this property is true, callbacks for this event are not invoked when the current target is disabled,
unless those callbacks are registered using the [CallbackOptions.IncludeDisabled](UIElements.CallbackOptions.IncludeDisabled.md) option.

Additional resources: CallbackEventHandler.RegisterCallback\_1
