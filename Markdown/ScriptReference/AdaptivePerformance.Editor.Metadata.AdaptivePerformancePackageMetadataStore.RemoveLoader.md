---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Editor.Metadata.AdaptivePerformancePackageMetadataStore.RemoveLoader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Editor.Metadata.AdaptivePerformancePackageMetadataStore.RemoveLoader.html"
source_sha256: af7b8bd2c95a3671986301c4de108239f8ad42c4041503132b42e6fb07736b81
---

# [AdaptivePerformancePackageMetadataStore](AdaptivePerformance.Editor.Metadata.AdaptivePerformancePackageMetadataStore.md).RemoveLoader

## Declaration

```csharp
public static bool RemoveLoader(AdaptivePerformance.AdaptivePerformanceManagerSettings settings,
string loaderTypeName,
BuildTargetGroup buildTargetGroup);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settings | An instance of [AdaptivePerformanceManagerSettings](AdaptivePerformance.AdaptivePerformanceManagerSettings.md) to add the loader to. |
| loaderTypeName | The full type name for the loader instance to remove from settings. |
| buildTargetGroup | The build target group being removed from. |

### Returns

**bool**
True if removal succeeds, false if not.

### Description

Remove a previously assigned loader from settings. If the loader type is unknown or
an instance of the loader can't be found in the project folder, no action is taken.  
  
 Removal will not delete the instance from the project folder.
