---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IEventHandler.SendEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IEventHandler.SendEvent.html"
source_sha256: 7bde6949d8c20fbfed33190877b11f0f5a0ac087a6494c4c9227950f603dbf0c
---

# [IEventHandler](UIElements.IEventHandler.md).SendEvent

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

The event is forwarded to the event dispatcher for processing.
For more information, refer to [Synthesize and send events](../Manual/UIE-Events-Synthesizing.md).
  
  
Additional resources: [IEventHandler.HandleEvent](UIElements.IEventHandler.HandleEvent.md), [EventDispatcher](UIElements.EventDispatcher.md), [EventBase](UIElements.EventBase.md)
