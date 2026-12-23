---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.EventBase_1.SetCreateFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.EventBase_1.SetCreateFunction.html"
source_sha256: 4d134711b8f0cd64ba97356d53e228b852b78213eebc8d6d03f09d97729a6823
---

# [EventBase<T0>](UIElements.EventBase_1.md).SetCreateFunction

## Declaration

```csharp
protected static void SetCreateFunction(Func<T> createMethod);
```

### Parameters

| Parameter | Description |
| --- | --- |
| createMethod | The creation function. |

### Description

Allows to provide a function to create the event instance without relying
on Activator.CreateInstance.
