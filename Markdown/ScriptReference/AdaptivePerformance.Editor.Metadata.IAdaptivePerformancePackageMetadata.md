---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Editor.Metadata.IAdaptivePerformancePackageMetadata.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Editor.Metadata.IAdaptivePerformancePackageMetadata.html"
source_sha256: e3c41dfb8f0d7430d5236cad9e5e019a329a97fe21e3d579e06d914f3c0e794d
---

# IAdaptivePerformancePackageMetadata

interface in
UnityEditor.AdaptivePerformance.Editor.Metadata

## Declaration

```csharp

```

### Description

Top-level package metadata interface. Create an instance of this interface to
provide metadata information for your package.

### Properties

| Property | Description |
| --- | --- |
| [isDefaultPlatformProvider](AdaptivePerformance.Editor.Metadata.IAdaptivePerformancePackageMetadata-isDefaultPlatformProvider.md) | Information about the status of being a default platform provider. The flag is set by the package info to define the status of a provider on a specific build platform. |
| [isDeprecated](AdaptivePerformance.Editor.Metadata.IAdaptivePerformancePackageMetadata-isDeprecated.md) | Information about the deprecation state of the package. The flag is set to identify deprecated packages. |
| [licenseURL](AdaptivePerformance.Editor.Metadata.IAdaptivePerformancePackageMetadata-licenseURL.md) | The full URL for the license for your package. The full URL is used to inform the user that a separate package license exists. Must point to the same license as the one in the package.json file which displays in the provider list. The user accepts the license by installing the provider. |
| [loaderMetadata](AdaptivePerformance.Editor.Metadata.IAdaptivePerformancePackageMetadata-loaderMetadata.md) | List of IAdaptivePerformanceLoaderMetadata instances describing the data about the loaders your package supports. |
| [packageId](AdaptivePerformance.Editor.Metadata.IAdaptivePerformancePackageMetadata-packageId.md) | The package id used to track and install the package. Must be the same value as the name keyword in the package.json file, otherwise installation will not be possible. |
| [packageName](AdaptivePerformance.Editor.Metadata.IAdaptivePerformancePackageMetadata-packageName.md) | User-facing package name. Should be the same as the value for the displayName keyword in the package.json file. |
| [settingsType](AdaptivePerformance.Editor.Metadata.IAdaptivePerformancePackageMetadata-settingsType.md) | The full type name for the settings type for your package. When your package is first installed, the Adaptive Performance Provider Management system will use this information to create an instance of your settings in Assets/Adaptive Performance/Settings. |
