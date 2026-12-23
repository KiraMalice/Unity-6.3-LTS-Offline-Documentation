---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.CallbackOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.CallbackOptions.html"
source_sha256: f42635a13efaf3824eec77fc8e9dffcfb7e55624dc917f59da5e7bb85612fd25
---

# CallbackOptions

enumeration

## Declaration

```csharp

```

### Description

Extra properties that can be used in CallbackEventHandler.RegisterCallback\_1.

### Properties

| Property | Description |
| --- | --- |
| [Default](UIElements.CallbackOptions.Default.md) | No option enabled. |
| [TrickleDown](UIElements.CallbackOptions.TrickleDown.md) | Callback reacts during the TrickleDown phase. If not set, callback reacts during the BubbleUp phase. |
| [IncludeDisabled](UIElements.CallbackOptions.IncludeDisabled.md) | Callback executes on disabled target even if the event has EventBase.ignoreDisabledElements. |
| [Once](UIElements.CallbackOptions.Once.md) | Callback is unregistered automatically after being successfully executed. |
| [Removable](UIElements.CallbackOptions.Removable.md) | Callback can be unregistered with CallbackEventHandler.UnregisterAllRemovableCallbacks. |
