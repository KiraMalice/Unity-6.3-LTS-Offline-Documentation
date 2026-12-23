---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-enableInternalProfiler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-enableInternalProfiler.html"
source_sha256: 1c898b42168591e0cd5e8dd6a82d435a8990705808700b4052ef872d7ed498e6
---

# [PlayerSettings](PlayerSettings.md).enableInternalProfiler

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool enableInternalProfiler;
```

### Description

Enables internal profiler.

Enables the internal profiler which collects performance data of the application and prints a report to the console. The report contains the number of milliseconds that it took for each Unity subsystem to execute on each frame. The data is averaged across 30 frames.
