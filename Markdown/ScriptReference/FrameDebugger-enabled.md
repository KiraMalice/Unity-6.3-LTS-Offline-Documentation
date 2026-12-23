---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FrameDebugger-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FrameDebugger-enabled.html"
source_sha256: a82e0a09022330917c5f32cf851e7a4e4e60ad955eb5a5a51137ba3af067f5c6
---

# [FrameDebugger](FrameDebugger.md).enabled

## Declaration

```csharp
public static bool enabled;
```

### Description

Queries whether the [Frame Debugger](../Manual/FrameDebugger.md) is enabled.

Most common use case is to pause or disable some rendering techniques or effects that alter their behavior
every frame. For example, various graphics techniques that jitter the camera projection every frame
would likely benefit from disabling the jitter while the Frame Debugger is active.  
  
Additional resources: [Frame Debugger](../Manual/FrameDebugger.md) documentation.
