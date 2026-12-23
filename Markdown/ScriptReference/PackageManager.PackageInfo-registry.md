---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.PackageInfo-registry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.PackageInfo-registry.html"
source_sha256: 19988724da8219ec14df60cfea233f66c8493afc287c4f2e003f3afdb31bc20f
---

# [PackageInfo](PackageManager.PackageInfo.md).registry

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public PackageManager.RegistryInfo registry;
```

### Description

The registry where the Package Manager might find this package.

This value always returns a registry, even if the package's [source](PackageManager.PackageInfo-source.md) is not [PackageSource.Registry](PackageManager.PackageSource.Registry.md) (such as an embedded package or a Git dependency). In that case, this value is set to the closest registry match even if the package isn't actually on that registry. For example, if your project uses a [scoped registry](../Manual/upm-scoped.md) with the `com.example.myscope` scope, and your embedded package is named `com.example.myscope.mypackage`, this property will be the [RegistryInfo](PackageManager.RegistryInfo.md) from the matching scoped registry.  
  
 For more information, see "Managing scoped registries for a project" in [Scoped Registries](../Manual/upm-scoped.md).
