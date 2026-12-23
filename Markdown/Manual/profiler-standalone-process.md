---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/profiler-standalone-process.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/profiler-standalone-process.html"
source_sha256: bd1d786a226c294ab8e303b7bf6a3de898e27df5a3f9765245f1dad67b35c38a
---

# Running the Profiler in its own process

To get better Profiler data when you target the Unity Editor or Play mode, use the Standalone Profiler, which launches the Profiler in its own dedicated process. The Standalone Profiler reduces overhead, because the Profiler isn’t profiling itself or sharing a process with your application or the Editor. The functionality and controls of the Profiler remain the same as when you run the Profiler in the same process as the Editor.

## Use the Standalone Profiler

To use the Standalone Profiler:

1. Go to **Window > Analysis > Profiler (Standalone process)**
2. Unity opens the Profiler outside of the Editor’s process in its own window

The Standalone Profiler takes longer to start up than opening it in the same process as the Editor. You can’t dock any Editor windows that are connected to the separate process to the main process’s windows.

When you restart the Editor, Unity doesn’t re-open the windows in the out-of-process Profiler.

## Additional resources

- [Profiler window reference](ProfilerWindow.md)
- [Collect performance data in Play mode](profiling-play-mode.md)
- [Collect performance data about the Unity Editor](profiling-edit-mode.md)
