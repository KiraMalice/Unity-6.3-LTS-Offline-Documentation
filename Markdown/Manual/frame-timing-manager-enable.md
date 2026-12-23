---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/frame-timing-manager-enable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/frame-timing-manager-enable.html"
source_sha256: 330c60baf6a4812f0746fee62abaa012535bf34bdce75899b1851858859f54af
---

# Enable frame timing statistics for release builds

[`FrameTimingManager`](../ScriptReference/FrameTimingManager.md) is disabled by default for [release builds](building-introduction.md) due to the GPU measurement overhead on some platforms and graphics APIs such as OpenGL ES.

`FrameTimingManager` is always active in development builds and the Unity Editor.

To enable frame timing statistics for release builds:

1. Go to **Edit** > **Project Settings** > **Player**.
2. Go to **Other Settings** > **Rendering**.
3. Enable the **Frame Timing Stats** property.

**Tip:** If you [use `ProfilerRecorder`](frame-timing-manager-record-timing-data.md) to collect data, then you don’t need to enable the **Frame Timing Stats** property.

If you use the OpenGL platform, you also need to enable the **OpenGL: Profiler GPU Recorders** property to measure GPU usage. To do this:

1. Go to **Edit** > **Project** > **Settings** > **Player**.
2. Go to **Other Settings** > **Rendering**.
3. Enable the **OpenGL: Profiler GPU** property.

## Additional resources

- [Get frame timing data](frame-timing-manager-get-timing-data.md)
- [Read frame timing data with ProfilerRecorder](frame-timing-manager-record-timing-data.md)
