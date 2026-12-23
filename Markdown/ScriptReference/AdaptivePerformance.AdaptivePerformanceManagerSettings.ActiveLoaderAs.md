---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceManagerSettings.ActiveLoaderAs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceManagerSettings.ActiveLoaderAs.html"
source_sha256: c4e5c5f2f34a359729bbffda2f9369ede1aeaac554e944c75ccc4678730c0b21
---

# [AdaptivePerformanceManagerSettings](AdaptivePerformance.AdaptivePerformanceManagerSettings.md).ActiveLoaderAs

## Declaration

```csharp
public T ActiveLoaderAs();
```

### Returns

**T**
The active loader as requested type, or null if no active loader currently exists.

### Description

Returns the current active loader, cast to the requested type. Useful shortcut when you need
to get the active loader as something less generic than AdaptivePerformanceLoader.
