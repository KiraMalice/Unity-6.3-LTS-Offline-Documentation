---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ControlContext.Manual.BeginMix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ControlContext.Manual.BeginMix.html"
source_sha256: db9a7397433e5252eee1f91e1f9feafa85da8cdab0be2ce1ea1b350f61d4ca6f
---

# [ControlContext.Manual](Audio.ControlContext.Manual.md).BeginMix

## Declaration

```csharp
public Nullable<RealtimeContext> BeginMix(ulong dspTick);
```

### Returns

**Nullable<RealtimeContext>**
A nullable [RealtimeContext](Audio.RealtimeContext.md).
This might hold no value in cases where audio is temporarily bypassed on the device, or similar.
You should only Manual.EndMix if there's a non-null return from this function.

### Description

Begin a mix.

"Mixes" in Unity span a period of time where you can issue processing calls.
They must be ended in pairs with a call to Manual.EndMix.
