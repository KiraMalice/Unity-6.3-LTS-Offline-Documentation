---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.MessageExtensions.SendMessage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.MessageExtensions.SendMessage.html"
source_sha256: b2edaa7997506b0c3ad47b33e646d2cb6545283383b5134d9dccd42c1b174b73
---

# [MessageExtensions](Audio.MessageExtensions.md).SendMessage

## Declaration

```csharp
public static Audio.ProcessorInstance.Response SendMessage(Audio.ControlContext context,
Audio.ProcessorInstance processorInstance,
T message);
```

### Returns

**Response**
[ProcessorInstance.Response.Handled](Audio.ProcessorInstance.Response.Handled.md) if this [ProcessorInstance](Audio.ProcessorInstance.md) acknowledged and processed the message,
[ProcessorInstance.Response.Unhandled](Audio.ProcessorInstance.Response.Unhandled.md) if not or ignored.

### Description

Send a message with a piece of data to be immediately evaluated by the ProcessorInstance.IControl\_1.OnMessage

This is an overload specifically for sending class types to processors.
  
  
Additional resources: [ControlContext.SendMessage](Audio.ControlContext.SendMessage.md)
