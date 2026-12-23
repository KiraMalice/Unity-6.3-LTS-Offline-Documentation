---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.BuildPipeline.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.BuildPipeline.html"
source_sha256: 441e7cb7da903954b4d93d79c1b2db0be369fe5eaf66c673249cf0407077ebe9
---

# BuildPipeline

class in
UnityEditor.iOS

## Declaration

```csharp

```

### Description

Provides iOS build pipeline events that let you supply resources and on-demand resource tags to the Xcode asset catalog during a build.

Subscribe to `collectResources` to register [Resource](iOS.Resource.md) objects that Unity writes into the generated `UnityData.xcassets` catalog. Subscribe to `collectInitialInstallTags` to mark on-demand resource tags for prefetch during initial app installation. Register subscriptions before the build runs, for example in a method decorated with `[InitializeOnLoadMethod]`.  
  
Additional resources: [Resource](iOS.Resource.md), [BuildPipeline.collectInitialInstallTags](iOS.BuildPipeline-collectInitialInstallTags.md).

### Events

| Event | Description |
| --- | --- |
| [collectInitialInstallTags](iOS.BuildPipeline-collectInitialInstallTags.md) | Raised when the build pipeline collects on-demand resource tags for initial app installation. |
| [collectResources](iOS.BuildPipeline-collectResources.md) | Raised when the build pipeline collects resources to add to the Xcode asset catalog. |

### Delegates

| Delegate | Description |
| --- | --- |
| [OnDemandTagsCollectorDelegate](iOS.BuildPipeline.OnDemandTagsCollectorDelegate.md) | Delegate function for supplying on-demand resource tag strings to the iOS build pipeline. |
| [ResourcesCollectorDelegate](iOS.BuildPipeline.ResourcesCollectorDelegate.md) | Delegate function for supplying Resource objects to the iOS build pipeline. |
