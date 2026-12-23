---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceLoaderHelper.GetLoadedSubsystem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceLoaderHelper.GetLoadedSubsystem.html"
source_sha256: 1cd44dba901c52f353422f0b8de67c4e204e11ed805db970fcdecfd8cb8a7ea3
---

# [AdaptivePerformanceLoaderHelper](AdaptivePerformance.AdaptivePerformanceLoaderHelper.md).GetLoadedSubsystem

## Declaration

```csharp
public T GetLoadedSubsystem();
```

### Returns

**T**
The loaded subsystem, or null if no subsystem found.

### Description

Gets the loaded subsystem of the specified type. This is implementation-specific, because implementations contain data on
what they have loaded and how best to get it.
