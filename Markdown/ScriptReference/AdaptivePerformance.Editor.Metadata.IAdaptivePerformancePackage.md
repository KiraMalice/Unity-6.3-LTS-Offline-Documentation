---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Editor.Metadata.IAdaptivePerformancePackage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Editor.Metadata.IAdaptivePerformancePackage.html"
source_sha256: d96c4ea2a5e20d472913c930dcc283460404187b4fd2d3b30f4430c15db71eb0
---

# IAdaptivePerformancePackage

interface in
UnityEditor.AdaptivePerformance.Editor.Metadata

## Declaration

```csharp

```

### Description

Implement this interface to provide package-level information and actions.  
  
 Adaptive Performance Provider Management will reflect on all types in the project to find implementers
of this interface. These instances are used to get information required to integrate
your package with the Adaptive Performance Provider Management system.

### Properties

| Property | Description |
| --- | --- |
| [metadata](AdaptivePerformance.Editor.Metadata.IAdaptivePerformancePackage-metadata.md) | Returns an instance of IAdaptivePerformancePackageMetadata. Information will be used to allow the Adaptive Performance Provider Management to provide settings and loaders through the settings UI. |

### Public Methods

| Method | Description |
| --- | --- |
| [PopulateNewSettingsInstance](AdaptivePerformance.Editor.Metadata.IAdaptivePerformancePackage.PopulateNewSettingsInstance.md) | Allows the package to configure new settings passed in. |
