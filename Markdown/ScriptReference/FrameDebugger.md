---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FrameDebugger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FrameDebugger.html"
source_sha256: 21a4b6ad33ee37a043e7617006fe070e93ca177537092d2a1216bbab360bd946
---

# FrameDebugger

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Controls the [Frame Debugger](../Manual/FrameDebugger.md) from a script.

The Frame Debugger lets you freeze playback for a running game on a particular frame and view the
individual draw calls that are used to render that frame. In some cases it can be useful to know
whether the Frame Debugger is currently active; you can use [FrameDebugger.enabled](FrameDebugger-enabled.md) to query that.
Most common use case is to pause or disable some rendering techniques or effects that alter their behavior
every frame. For example, various graphics techniques that jitter the camera projection every frame
would likely benefit from disabling the jitter while the Frame Debugger is active.  
  
Additional resources: [Frame Debugger](../Manual/FrameDebugger.md) documentation.

### Static Properties

| Property | Description |
| --- | --- |
| [enabled](FrameDebugger-enabled.md) | Queries whether the Frame Debugger is enabled. |
