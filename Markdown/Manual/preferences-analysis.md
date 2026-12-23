---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/preferences-analysis.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/preferences-analysis.html"
source_sha256: 9c853584e381dd501992c6067ffad566b51e4e2724c0d4adfea2940a96fcd60b
---

# Analysis preferences reference

The **Analysis** preferences define settings for the [Profiler](Profiler.md).. To open the preferences, go to **Edit > Preferences > Analysis** (macOS: **Unity > Settings > Analysis**).

## Profiler

Contains settings for the [Profiler](Profiler.md) window.

| **Setting** | **Description** |
| --- | --- |
| **Profiler Capture Storage Path** | Set the default folder where Unity saves [Profiler captures](ProfilerWindow.md#captures-list). |
| **Frame count** | Set the maximum number of frames for the Profiler to capture. You can set this number between 600 and 4,000. A higher number of loaded frames increases the memory usage of the Unity Editor. |
| **Automatic memory management** | Automatically manage Profiler memory usage. When the system memory usage is at a critical level and the Profiler uses more than 75% of the Editor memory, Unity discards data until the system memory usage is back to a normal state, or the Profiler uses less than 25% of Editor memory. |
| **Show stats for current frame** | Display annotations on the frame indicator when you select [**Current frame**](ProfilerWindow.md). By default, when you select the **Current Frame** button, the frame indicator line doesn’t have annotations with the stats for the current frame. This is because the stats annotations might make it difficult to view data in real-time. |
| **Default recording state** | Select the recording state to open the Profiler in. Choose from the following options:  - **Remember**: Remembers whether you have enabled or disabled the **Record** button during your session and keeps it at its last state next time you open the Profiler window. - **Enabled**: Keeps the **Record** button enabled between sessions. - **Disabled**: Disables the **Record** button between sessions, regardless of whether you changed its state during your profiling session. |
| **Default editor target mode on start** | Select the default mode for the [Target Selection](ProfilerWindow.md) dropdown. Choose from either **Play Mode** or **Edit Mode**. |
| **Custom connection ID** | Set the connection name displayed in the Target Selection dropdown of the [Profiler Window](ProfilerWindow.md) or [Console Window](Console.md) for the device that’s running your application. |
| **Target Frames Per Second** (Highlights Module) | Set the target frames per second that the [Highlights Profiler module](ProfilerHighlights.md) uses. The Highlights Profiler module flags any frames that exceed the budget for this target frame rate. |

## Additional resources

- [Project Settings reference](comp-ManagerGroup.md)
- [Profiler introduction](profiler-introduction.md)
