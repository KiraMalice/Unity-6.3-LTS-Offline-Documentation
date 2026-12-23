---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Editor.Metadata.AdaptivePerformancePackageMetadataStore.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Editor.Metadata.AdaptivePerformancePackageMetadataStore.html"
source_sha256: edff37dd6f51d770c3c0e87bdac2b755294c17cbb653c462f74c33722a129fd9
---

# AdaptivePerformancePackageMetadataStore

class in
UnityEditor.AdaptivePerformance.Editor.Metadata

## Declaration

```csharp

```

### Description

Provide access to the metadata store. Currently only usable as a way to assign and remove loaders
to or from an [AdaptivePerformanceManagerSettings](AdaptivePerformance.AdaptivePerformanceManagerSettings.md) instance.

### Static Methods

| Method | Description |
| --- | --- |
| [AssignLoader](AdaptivePerformance.Editor.Metadata.AdaptivePerformancePackageMetadataStore.AssignLoader.md) | Assigns a loader of type loaderTypeName to the settings instance. Will instantiate an instance if one can't be found in the user's project folder before assigning it. |
| [RemoveLoader](AdaptivePerformance.Editor.Metadata.AdaptivePerformancePackageMetadataStore.RemoveLoader.md) | Remove a previously assigned loader from settings. If the loader type is unknown or an instance of the loader can't be found in the project folder, no action is taken. Removal will not delete the instance from the project folder. |
