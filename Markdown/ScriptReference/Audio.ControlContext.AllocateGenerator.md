---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ControlContext.AllocateGenerator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ControlContext.AllocateGenerator.html"
source_sha256: f4ea1005e0e979125669460934ef0e65bf8c18c4d9b16e035be2a451d5b20726
---

# [ControlContext](Audio.ControlContext.md).AllocateGenerator<TRealtime,TControl>(TRealtime,TControl,AudioFormat?,CreationParameters)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| controlState | The initial state available from the control thread. |
| realtimeState | The initial state available from the control thread. |
| nestedFormat | If not null, the returned [GeneratorInstance](Audio.GeneratorInstance.md) will be treated as nested and use this format. |
| creationParameters | Additional parameters and initialization state for the processor. This is generally received from [IAudioGenerator.CreateInstance](Audio.IAudioGenerator.CreateInstance.md) |

### Returns

**void**
A [GeneratorInstance](Audio.GeneratorInstance.md) you own and control, that must later be destroyed with [ControlContext.Destroy](Audio.ControlContext.Destroy.md).

### Description

Allocate a [GeneratorInstance](Audio.GeneratorInstance.md) with the specified realtime and control state.

This can generally be used to render the output of a [IAudioGenerator](Audio.IAudioGenerator.md), potentially from within another [GeneratorInstance](Audio.GeneratorInstance.md).
  
  
Additional resources: [IAudioGenerator.CreateInstance](Audio.IAudioGenerator.CreateInstance.md)
