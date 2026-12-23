---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ControlContext.SendMessage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ControlContext.SendMessage.html"
source_sha256: 775c1cb7e60b43767894140a1b8cea933bd9679c26ece9d3aaec58e913f77563
---

# [ControlContext](Audio.ControlContext.md).SendMessage

## Declaration

```csharp
public Audio.ProcessorInstance.Response SendMessage(Audio.ProcessorInstance processorInstance,
ref T message);
```

### Returns

**Response**
[ProcessorInstance.Response.Handled](Audio.ProcessorInstance.Response.Handled.md) if acknowledged and processed the message,
[ProcessorInstance.Response.Unhandled](Audio.ProcessorInstance.Response.Unhandled.md) if not or ignored.

### Description

Send a message with a piece of data to be immediately evaluated by the ProcessorInstance.IControl\_1.OnMessage.

The will be passed to the by reference, so the can modify it.
