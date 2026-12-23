---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Editor.Metadata.IAdaptivePerformanceLoaderMetadata.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Editor.Metadata.IAdaptivePerformanceLoaderMetadata.html"
source_sha256: 805d48d5a1221c5b0e1e80eb4e215ffbc75150afec29a97af3c49c4ef43b4a15
---

# IAdaptivePerformanceLoaderMetadata

interface in
UnityEditor.AdaptivePerformance.Editor.Metadata

## Declaration

```csharp

```

### Description

Provides an interface for describing specific loader metadata. Package authors should implement
this interface for each loader they provide in their package.

### Properties

| Property | Description |
| --- | --- |
| [loaderName](AdaptivePerformance.Editor.Metadata.IAdaptivePerformanceLoaderMetadata-loaderName.md) | The user-facing name for this loader. Will be used to populate the list in the Adaptive Performance Provider Management UI. |
| [loaderType](AdaptivePerformance.Editor.Metadata.IAdaptivePerformanceLoaderMetadata-loaderType.md) | The full type name for this loader. This is used to allow management to find and create instances of supported loaders for your package. When your package is first installed, the Adaptive Performance Provider Management system will use this information to create instances of your loaders in Assets/Adaptive Performance/Loaders. |
| [priority](AdaptivePerformance.Editor.Metadata.IAdaptivePerformanceLoaderMetadata-priority.md) | Defines the priority of the loader. The higher the number, the higher the priority. Basic provider will take 0, google provider takes 1, and samsung provider will take 2. If a user takes the already taken value, the order will not be guaranteed. |
| [supportedBuildTargets](AdaptivePerformance.Editor.Metadata.IAdaptivePerformanceLoaderMetadata-supportedBuildTargets.md) | The full list of supported build targets for this loader. This allows the UI to only show the loaders appropriate for a specific build target. Returning an empty list or a list containing just BuildTargetGroup.Unknown will make this loader invisible in the UI. |
