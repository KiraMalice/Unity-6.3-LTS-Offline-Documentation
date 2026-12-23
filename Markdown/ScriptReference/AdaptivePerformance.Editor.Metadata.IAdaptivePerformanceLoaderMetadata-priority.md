---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Editor.Metadata.IAdaptivePerformanceLoaderMetadata-priority.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Editor.Metadata.IAdaptivePerformanceLoaderMetadata-priority.html"
source_sha256: 2de1441bb6fbce7f1127106edffc438de64a0606a76b6631fcbe94002a7f1f2e
---

# [IAdaptivePerformanceLoaderMetadata](AdaptivePerformance.Editor.Metadata.IAdaptivePerformanceLoaderMetadata.md).priority

## Declaration

```csharp
public int priority;
```

### Description

Defines the priority of the loader. The higher the number, the higher the priority.
Basic provider will take 0, google provider takes 1, and samsung provider will take 2.
If a user takes the already taken value, the order will not be guaranteed.
