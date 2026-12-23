---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceLoaderHelper.Deinitialize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceLoaderHelper.Deinitialize.html"
source_sha256: f56599638aae539783297a6e026b0739f998e01f6f072ade9be91503f0678036
---

# [AdaptivePerformanceLoaderHelper](AdaptivePerformance.AdaptivePerformanceLoaderHelper.md).Deinitialize

## Declaration

```csharp
public bool Deinitialize();
```

### Returns

**bool**
True if de-initialization was successful.

### Description

Override of Deinitialize to provide for clearing the instance map.  
  
 If you override Deinitialize in your subclass, you must call the base
implementation to allow the instance map tp be cleaned up correctly.
