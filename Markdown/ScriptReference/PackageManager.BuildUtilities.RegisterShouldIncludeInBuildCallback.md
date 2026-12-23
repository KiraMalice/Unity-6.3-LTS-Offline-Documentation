---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.BuildUtilities.RegisterShouldIncludeInBuildCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.BuildUtilities.RegisterShouldIncludeInBuildCallback.html"
source_sha256: 0ca2cd305a3676f6a5712fb0373f411378dd8464e141a49afe92d04b78f3d53f
---

**Method group is Obsolete**

# [BuildUtilities](PackageManager.BuildUtilities.md).RegisterShouldIncludeInBuildCallback

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
Obsolete 


public static void RegisterShouldIncludeInBuildCallback(IShouldIncludeInBuildCallback cb);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cb | Object of a class that implements the IShouldIncludeInBuildCallback interface. |

### Description

Registers a callback object for a package.

During a build operation, the Unity Package Manager invokes the IShouldIncludeInBuildCallback.ShouldIncludeInBuild method for each managed plugin (DLL) in the package whose name is IShouldIncludeInBuildCallback.PackageName. The callback implementation must return **true** for plugins that should be included in the build and **false** for plugins that should be excluded from the build.  
  
 Only one IShouldIncludeInBuildCallback callback object can be registered per package.
