---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ControlContext.Manual.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ControlContext.Manual.html"
source_sha256: eb0db3214b133a63d8ef8c8b8f0480b47a96fd241fee275155c843d22c25a8b9
---

# Manual

struct in
UnityEngine.Audio

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

## Declaration

```csharp

```

### Description

A manually-managed [ControlContext](Audio.ControlContext.md) for usage outside of the normal Unity audio system (tests, custom audio system).

This allows you to drive normally automatic functionality on scriptable processors contained within this [ControlContext](Audio.ControlContext.md).
It's currently undefined behaviour to call any APIs from different threads simultaneously, so this can currently only be used for "offline usage".

### Properties

| Property | Description |
| --- | --- |
| [context](Audio.ControlContext.Manual-context.md) | The context being manually driven. |

### Public Methods

| Method | Description |
| --- | --- |
| [BeginMix](Audio.ControlContext.Manual.BeginMix.md) | Begin a mix. |
| [Dispose](Audio.ControlContext.Manual.Dispose.md) | Dispose a custom-created ControlContext. |
| [EndMix](Audio.ControlContext.Manual.EndMix.md) | End a previously begun mix, additionally rendering any RootOutputInstances into . |
| [Update](Audio.ControlContext.Manual.Update.md) | Update and submit any queued commands found on ControlContext, making them available to the mixing functionality functions. |
