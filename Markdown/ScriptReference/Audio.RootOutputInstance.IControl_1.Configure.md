---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.RootOutputInstance.IControl_1.Configure.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.RootOutputInstance.IControl_1.Configure.html"
source_sha256: 695067c730aba4ce625d380b92538e88e2fe9f6331a4f5056f51df2320642a26
---

# [RootOutputInstance.IControl<T0>](Audio.RootOutputInstance.IControl_1.md).Configure(ControlContext,TRealtime,AudioFormat)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| realtime | The realtime instance that will be used in the processing thread. In case of reconfiguration, the is temporarily suspended from processing, and you can safely modify its properties. |
| format | The updated system format. This is the same as [ControlContext](Audio.ControlContext.md) runs with. |
| context | The context this [RootOutputInstance](Audio.RootOutputInstance.md) is being configured from. |

### Returns

**void**
Optionally you can return a non-default [JobHandle](Unity.Jobs.JobHandle.md) allowing you to do heavier configuration/setup on a worker thread.

### Description

Called to configure the [RootOutputInstance](Audio.RootOutputInstance.md) before it is used, and when the audio system reconfigures.

Additional resources: [AudioSettings.Reset](AudioSettings.Reset.md)
