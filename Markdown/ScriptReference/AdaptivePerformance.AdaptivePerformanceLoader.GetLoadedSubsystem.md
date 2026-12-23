---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceLoader.GetLoadedSubsystem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceLoader.GetLoadedSubsystem.html"
source_sha256: ce57be8ce4f959f0f6b7e254fa97c150ec971b94c01be032b0f040e70e0aba09
---

# [AdaptivePerformanceLoader](AdaptivePerformance.AdaptivePerformanceLoader.md).GetLoadedSubsystem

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
