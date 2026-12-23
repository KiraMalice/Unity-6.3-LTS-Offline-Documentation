---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUserBuildSettings-connectProfiler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUserBuildSettings-connectProfiler.html"
source_sha256: e1cc560b1b1b330b384c28cc5a525174a37c73f3e6610ef9d5b19d54a5d2f27a
---

# [EditorUserBuildSettings](EditorUserBuildSettings.md).connectProfiler

## Declaration

```csharp
public static bool connectProfiler;
```

### Description

Start the player with a connection to the profiler.

When the build is started, an open Profiler Window will automatically connect to the Player and start profiling. When the Player is build with the [BuildOptions.AutoRunPlayer](BuildOptions.AutoRunPlayer.md) option enabled, the Editor will also automatically open the Profiler Window. You can also set this property in the Unity Editor using the [Autoconnect Profiler](../Manual/build-profiles-reference.md#shared-build-settings) setting on the **Build Profiles** window.
