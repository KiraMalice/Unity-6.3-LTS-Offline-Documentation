---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Editor.AdaptivePerformancePackageInitializationBase.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Editor.AdaptivePerformancePackageInitializationBase.html"
source_sha256: cb9e1d810838b5078a6a82c71c7fc475df6b8ab16c0ee1737756d400c0ff2448
---

# AdaptivePerformancePackageInitializationBase

interface in
UnityEditor.AdaptivePerformance.Editor

## Declaration

```csharp

```

### Description

An interface for automating the initial setup of a provider package.

Implement this interface to automatically create default [AdaptivePerformanceLoader](AdaptivePerformance.AdaptivePerformanceLoader.md) and settings assets when the package is installed. This one-time initialization process ensures that the necessary assets exist without requiring manual configuration by the user.

### Properties

| Property | Description |
| --- | --- |
| [LoaderFullTypeName](AdaptivePerformance.Editor.AdaptivePerformancePackageInitializationBase.LoaderFullTypeName.md) | The loader full type name for this package |
| [LoaderTypeName](AdaptivePerformance.Editor.AdaptivePerformancePackageInitializationBase.LoaderTypeName.md) | The loader type name for this package |
| [PackageInitKey](AdaptivePerformance.Editor.AdaptivePerformancePackageInitializationBase.PackageInitKey.md) | Package initialization key |
| [PackageName](AdaptivePerformance.Editor.AdaptivePerformancePackageInitializationBase.PackageName.md) | Package name property |
| [SettingsFullTypeName](AdaptivePerformance.Editor.AdaptivePerformancePackageInitializationBase.SettingsFullTypeName.md) | The settings full type name for this package |
| [SettingsTypeName](AdaptivePerformance.Editor.AdaptivePerformancePackageInitializationBase.SettingsTypeName.md) | The settings type name for this package |

### Public Methods

| Method | Description |
| --- | --- |
| [PopulateSettingsOnInitialization](AdaptivePerformance.Editor.AdaptivePerformancePackageInitializationBase.PopulateSettingsOnInitialization.md) | Initialize package settings |
