---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FrameTiming-cpuMainThreadPresentWaitTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FrameTiming-cpuMainThreadPresentWaitTime.html"
source_sha256: a084092692f65f9f24a131afe0d43a1b98557713e010cf91ba32c7c95e85b30f
---

# [FrameTiming](FrameTiming.md).cpuMainThreadPresentWaitTime

## Declaration

```csharp
public double cpuMainThreadPresentWaitTime;
```

### Description

The CPU time the last frame spent in waiting for Present on the main thread, in ms.

This is the sum of shown `[wait]` blocks. It includes waits for `Present()` and the target fps. It's harder to show GPU work time because it starts somewhere in the middle of scene rendering and finishes on the next frame's sync point with the previous frame.  
  
Additional resources: [Get frame timing data](../Manual/frame-timing-manager-get-timing-data.md).
