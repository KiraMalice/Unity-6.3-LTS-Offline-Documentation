---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GfxThreadingMode.SplitJobs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GfxThreadingMode.SplitJobs.html"
source_sha256: c4d8fd9884521cbe7ac7c6ec0700a937905f99f7adb1bf3e69a2601f5fe72cce
---

# [GfxThreadingMode](GfxThreadingMode.md).SplitJobs

## Declaration

```csharp

```

### Description

Split Graphics Jobs.

Main thread starts worker threads to write Unity graphics commands. Render thread reads Unity graphics commands converts them to native graphics commands. The render thread also starts worker threads to write native graphics commands.
