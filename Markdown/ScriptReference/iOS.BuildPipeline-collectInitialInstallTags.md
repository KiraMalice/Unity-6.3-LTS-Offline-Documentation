---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.BuildPipeline-collectInitialInstallTags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.BuildPipeline-collectInitialInstallTags.html"
source_sha256: ce3be878dcedd1401f2e4fc4929084ea6fdc4381f9cd589bf6047cef83662d6c
---

# [BuildPipeline](iOS.BuildPipeline.md).collectInitialInstallTags

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | [OnDemandTagsCollectorDelegate](iOS.BuildPipeline.OnDemandTagsCollectorDelegate.md) method to subscribe to this event. |

### Description

Raised when the build pipeline collects on-demand resource tags for initial app installation.

Subscribe using an [OnDemandTagsCollectorDelegate](iOS.BuildPipeline.OnDemandTagsCollectorDelegate.md) method. The iOS system prefetches resources with these tags immediately after the user installs the app. Enable **On Demand Resources** in **Player Settings** > **iOS** > **On Demand Resources** for tags to have any effect at runtime.
