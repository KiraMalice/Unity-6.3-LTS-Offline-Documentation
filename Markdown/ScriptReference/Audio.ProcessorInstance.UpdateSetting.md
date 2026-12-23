---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ProcessorInstance.UpdateSetting.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ProcessorInstance.UpdateSetting.html"
source_sha256: 902a37de4ea61a25093e386878a09a3072fa9077f16b3c1ed3f8d8eb3334cc0d
---

# UpdateSetting

enumeration

## Declaration

```csharp

```

### Description

Settings controlling how a [ProcessorInstance](Audio.ProcessorInstance.md) is updated over the course of its lifetime.

Additional resources: ProcessorInstance.CreationParameters, ProcessorInstance.IControl\_1.Update, [ProcessorInstance.IRealtime.Update](Audio.ProcessorInstance.IRealtime.Update.md)

### Properties

| Property | Description |
| --- | --- |
| [Default](Audio.ProcessorInstance.UpdateSetting.Default.md) | The default update setting for a ProcessorInstance. |
| [NeverUpdate](Audio.ProcessorInstance.UpdateSetting.NeverUpdate.md) | Never invoke ProcessorInstance.IControl\_1.Update on this processor nor ProcessorInstance.IRealtime.Update. |
| [UpdateIfDataIsAvailable](Audio.ProcessorInstance.UpdateSetting.UpdateIfDataIsAvailable.md) | Invoke ProcessorInstance.IControl\_1.Update or ProcessorInstance.IRealtime.Update only if data has been sent or returned from ProcessorInstance.Pipe.SendData since the last update. |
| [UpdateAlways](Audio.ProcessorInstance.UpdateSetting.UpdateAlways.md) | Always invoke ProcessorInstance.IControl\_1.Update or ProcessorInstance.IRealtime.Update on this ProcessorInstance on every update. |
