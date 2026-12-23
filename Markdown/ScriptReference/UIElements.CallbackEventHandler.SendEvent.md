---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.CallbackEventHandler.SendEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.CallbackEventHandler.SendEvent.html"
source_sha256: f41c8a476b1747aa27210009c83b3d74eaf1c8cb59b0e5ff923eba3a89599d05
---

# [CallbackEventHandler](UIElements.CallbackEventHandler.md).SendEvent

## Declaration

```csharp
public void SendEvent(UIElements.EventBase e);
```

### Parameters

| Parameter | Description |
| --- | --- |
| e | The event to send. |

### Description

Sends an event to the event handler.

UI Toolkit sends events to visual elements through the panel. The event is sent to the event handler's registered callbacks.
For more information, refer to [Synthesize and send events](../Manual/UIE-Events-Synthesizing.md).
  
  
Additional resources: [IEventHandler](UIElements.IEventHandler.md)
