---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ProcessorInstance.IControl_1.OnMessage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ProcessorInstance.IControl_1.OnMessage.html"
source_sha256: c4a7825053e5f282b29f3e31e8881a82c632d60fa0a5dc9e695c7a075dfef31f
---

# [ProcessorInstance.IControl<T0>](Audio.ProcessorInstance.IControl_1.md).OnMessage

## Declaration

```csharp
public Audio.ProcessorInstance.Response OnMessage(Audio.ControlContext context,
Pipe pipe,
VersionControl.Message message);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Context the processor is in. |
| pipe | Cross-thread communications pipe. |
| message | The message someone sent to you through [ControlContext.SendMessage](Audio.ControlContext.SendMessage.md). The contents are sent by reference, so you can modify them and the sender will see the changes. |

### Returns

**Response**
Response.Handled if this [ProcessorInstance](Audio.ProcessorInstance.md) acknowledged and processed the message,
Response.Unhandled if not or ignored.

### Description

Called immediately from [ControlContext.SendMessage](Audio.ControlContext.SendMessage.md) when a message was sent to this [ProcessorInstance](Audio.ProcessorInstance.md).
