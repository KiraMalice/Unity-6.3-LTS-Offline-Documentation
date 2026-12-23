---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Editor.Metadata.AdaptivePerformancePackageMetadataStore.AssignLoader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Editor.Metadata.AdaptivePerformancePackageMetadataStore.AssignLoader.html"
source_sha256: c9e3fbbbef2956fd62993033fdb9fb0b506a67956b6ab2f2cef3a6cd8448048f
---

# [AdaptivePerformancePackageMetadataStore](AdaptivePerformance.Editor.Metadata.AdaptivePerformancePackageMetadataStore.md).AssignLoader

## Declaration

```csharp
public static bool AssignLoader(AdaptivePerformance.AdaptivePerformanceManagerSettings settings,
string loaderTypeName,
BuildTargetGroup buildTargetGroup);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settings | An instance of [AdaptivePerformanceManagerSettings](AdaptivePerformance.AdaptivePerformanceManagerSettings.md) to add the loader to. |
| loaderTypeName | The full type name for the loader instance to assign to settings. |
| buildTargetGroup | The build target group being assigned to. |

### Returns

**bool**
True if assignment succeeds, false if not.

### Description

Assigns a loader of type loaderTypeName to the settings instance. Will instantiate an
instance if one can't be found in the user's project folder before assigning it.
