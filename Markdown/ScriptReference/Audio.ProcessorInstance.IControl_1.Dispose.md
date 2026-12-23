---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ProcessorInstance.IControl_1.Dispose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ProcessorInstance.IControl_1.Dispose.html"
source_sha256: a91ff128d6fce503e1e3c3bb5170a60f832fd3c9ace2b89d7548dc4e115735eb
---

# [ProcessorInstance.IControl<T0>](Audio.ProcessorInstance.IControl_1.md).Dispose

## Declaration

```csharp
public void Dispose(Audio.ControlContext context,
ref TRealtime realtime);
```

### Description

Called when the generator is destroyed, after having left the processing thread.

Here you can clean up any resources that were allocated for the control or realtime thread.
It may take an indeterminate amount of time between [ControlContext.Destroy](Audio.ControlContext.Destroy.md) is called and this
will be called, and there may be any number of [Update](PlayerLoop.Update.md) calls inbetween.
This is because destroying realtimes is an asynchronous process.
  
  
Additional resources: [RootOutputInstance.IRealtime.RemovedFromProcessing](Audio.RootOutputInstance.IRealtime.RemovedFromProcessing.md), [ControlContext.Destroy](Audio.ControlContext.Destroy.md)
