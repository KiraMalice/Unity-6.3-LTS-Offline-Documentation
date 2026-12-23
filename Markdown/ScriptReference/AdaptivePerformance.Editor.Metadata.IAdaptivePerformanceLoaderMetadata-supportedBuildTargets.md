---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Editor.Metadata.IAdaptivePerformanceLoaderMetadata-supportedBuildTargets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Editor.Metadata.IAdaptivePerformanceLoaderMetadata-supportedBuildTargets.html"
source_sha256: 815f9d363f90dba549ee9abce71aada73413ca4cdd54deabcf8a17f922234af0
---

# [IAdaptivePerformanceLoaderMetadata](AdaptivePerformance.Editor.Metadata.IAdaptivePerformanceLoaderMetadata.md).supportedBuildTargets

## Declaration

```csharp
public List<BuildTargetGroup> supportedBuildTargets;
```

### Description

The full list of supported build targets for this loader. This allows the UI to only show the
loaders appropriate for a specific build target.  
  
 Returning an empty list or a list containing just [BuildTargetGroup.Unknown](https://docs.unity3d.com/ScriptReference/BuildTargetGroup.Unknown.html) will make this
loader invisible in the UI.
