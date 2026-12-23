---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.BuildPipeline-collectResources.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.BuildPipeline-collectResources.html"
source_sha256: cff3eed7d54f5f12569fac72a40546a65240481952a6a09fc81c030d2d81a02f
---

# [BuildPipeline](iOS.BuildPipeline.md).collectResources

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | [ResourcesCollectorDelegate](iOS.BuildPipeline.ResourcesCollectorDelegate.md) method to subscribe to this event. |

### Description

Raised when the build pipeline collects resources to add to the Xcode asset catalog.

Subscribe using an [ResourcesCollectorDelegate](iOS.BuildPipeline.ResourcesCollectorDelegate.md) method. The build pipeline calls each subscribed method once per build. Resources can include plain files or device-variant sets. Use [Resource.AddOnDemandResourceTags](iOS.Resource.AddOnDemandResourceTags.md) to mark resources for on-demand delivery. Resources without tags are included in the initial app bundle.
