---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.BuildPipeline.OnDemandTagsCollectorDelegate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.BuildPipeline.OnDemandTagsCollectorDelegate.html"
source_sha256: 0da1ba8d045510bca4e10c681613d1019983ae07f2ccf0c6d9da5380df440416
---

# [BuildPipeline](iOS.BuildPipeline.md).OnDemandTagsCollectorDelegate

## Declaration

```csharp
public delegate string[] OnDemandTagsCollectorDelegate();
```

### Description

Delegate function for supplying on-demand resource tag strings to the iOS build pipeline.

Methods matching this signature return an array of tag strings. The build pipeline calls all subscribed methods during the build and marks the returned tags for initial install in the generated Xcode project.  
  
Additional resources: [BuildPipeline.collectInitialInstallTags](iOS.BuildPipeline-collectInitialInstallTags.md).
