---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.GeneratorInstance.IControl_1.Configure.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.GeneratorInstance.IControl_1.Configure.html"
source_sha256: a6ee89ba8896dd037dc4e568e394072db60686ceeec7712d9cb8a55884850d52
---

# [GeneratorInstance.IControl<T0>](Audio.GeneratorInstance.IControl_1.md).Configure(ControlContext,TRealtime,AudioFormat,Setup,Properties)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| realtime | In case of reconfiguration, the is temporarily suspended from processing, and you can safely modify its properties. |
| context | The [ControlContext](Audio.ControlContext.md) associated with this call. |
| format | The format you're being suggested to use, for optimal performance. You must initialize to either this or a value of your choosing. |
| properties | Additional properties you can set, or leave as default. |
| setup | Out parameter where you must configure the sample rate and [AudioSpeakerMode](AudioSpeakerMode.md) this [GeneratorInstance](Audio.GeneratorInstance.md) must run at. The system enforces this to be true for you, and anyone using this [GeneratorInstance](Audio.GeneratorInstance.md) will handle conversion to another [AudioFormat](Audio.AudioFormat.md) if needed. |

### Description

Called to configure the [GeneratorInstance](Audio.GeneratorInstance.md) before it is used, and when the audio system reconfigures.
A default implementation will set the and based on the
.

Additional resources: [ControlContext.GetConfiguration](Audio.ControlContext.GetConfiguration.md), GeneratorInstance.Configuration
