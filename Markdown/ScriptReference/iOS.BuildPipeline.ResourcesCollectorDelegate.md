---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.BuildPipeline.ResourcesCollectorDelegate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.BuildPipeline.ResourcesCollectorDelegate.html"
source_sha256: 83f73dee344c3a95a8396d7ae1c48a86bd4978f491f0ea36e4d476334100d743
---

# [BuildPipeline](iOS.BuildPipeline.md).ResourcesCollectorDelegate

## Declaration

```csharp
public delegate Resource[] ResourcesCollectorDelegate();
```

### Description

Delegate function for supplying Resource objects to the iOS build pipeline.

Methods matching this signature return an array of [Resource](iOS.Resource.md) objects. The build pipeline calls all subscribed methods during the build and merges the results into the Xcode asset catalog.  
  
Additional resources: [BuildPipeline.collectResources](iOS.BuildPipeline-collectResources.md).
