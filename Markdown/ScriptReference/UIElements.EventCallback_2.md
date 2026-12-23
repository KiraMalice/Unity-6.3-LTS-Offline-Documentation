---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.EventCallback_2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.EventCallback_2.html"
source_sha256: b621e9e7bd2f3bf079a212481311cb7205c78a36333991cf7c95aca977d6ff5d
---

# EventCallback<T0,T1>

## Declaration

```csharp
public delegate void EventCallback<T0,T1>(TEventType evt,
TCallbackArgs userArgs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| evt | The event instance. |
| userArgs | The user argument instance. |

### Description

Defines the structure of a callback that can be registered onto an element for an event type,
along with a custom user defined argument.
