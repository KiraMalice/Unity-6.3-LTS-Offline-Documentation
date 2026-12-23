---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.PackageInfo-isDirectDependency.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.PackageInfo-isDirectDependency.html"
source_sha256: 2e7281817e157f0dd8a65fd7ed66d82264f73cac5e5a6451bac4d0111a79a008
---

# [PackageInfo](PackageManager.PackageInfo.md).isDirectDependency

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public bool isDirectDependency;
```

### Description

If the package is a direct dependency of the project.

Direct dependencies are packages that you have explicitly included in your project, either by adding them using the package manager, or including them in the manifest file. They are called a direct dependency because your project is explicitly dependent on them.  
  
Indirect dependencies are packages which are also installed in your project, but only because they are a dependency of another package in your project.
