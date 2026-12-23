---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ControlContext.AllocateRootOutput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ControlContext.AllocateRootOutput.html"
source_sha256: da3c1a9751f31752e6ae09c1be34217ff06acd0155080891196b4f0d36dc3d91
---

# [ControlContext](Audio.ControlContext.md).AllocateRootOutput

## Declaration

```csharp
public Audio.RootOutputInstance AllocateRootOutput(ref TRealtime realtimeState,
ref TControl controlState,
ref Audio.ProcessorInstance.CreationParameters creationParameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| controlState | The initial state available from the control thread. |
| realtimeState | The initial state available from the control thread. |
| creationParameters | Additional parameters and initialization state for the processor. |

### Returns

**RootOutputInstance**
A [RootOutputInstance](Audio.RootOutputInstance.md) you own and control, that must later be destroyed with [ControlContext.Destroy](Audio.ControlContext.Destroy.md).

### Description

Allocate a [RootOutputInstance](Audio.RootOutputInstance.md) with the specified processor and control state.

[RootOutputInstance](Audio.RootOutputInstance.md)s have low-level acces to the threading model of the audio system and the final audio output,
and are generally used to integrate larger internal or external audio systems.
