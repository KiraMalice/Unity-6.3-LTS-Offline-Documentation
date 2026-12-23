---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.IShouldIncludeInBuildCallback.ShouldIncludeInBuild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.IShouldIncludeInBuildCallback.ShouldIncludeInBuild.html"
source_sha256: a82b38f819cb08402a7f02af56ef1bc63ee76a612aabbfcad9c3cdffcca4afe1
---

**Method group is Obsolete**

# [IShouldIncludeInBuildCallback](PackageManager.IShouldIncludeInBuildCallback.md).ShouldIncludeInBuild

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
Obsolete 


public bool ShouldIncludeInBuild(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The absolute path of the managed plugin to include or exclude. |

### Returns

**bool**
Returns **true** to include the plugin identified by `path` in the build; otherwise, returns **false**.

### Description

Determines whether to include a managed plugin in a build.

Predicate invoked during a build to determine whether to include a managed plugin (DLL) in the associated package.
