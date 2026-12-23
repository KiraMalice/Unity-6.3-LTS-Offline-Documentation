---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.SendEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.SendEvent.html"
source_sha256: 75356a86170790dcccd50202a2e9f7cc2db13b67dca8e124b8807d41c471847f
---

# [VisualElement](UIElements.VisualElement.md).SendEvent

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
