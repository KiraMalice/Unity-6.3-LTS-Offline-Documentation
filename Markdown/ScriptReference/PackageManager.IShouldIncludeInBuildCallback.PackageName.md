---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.IShouldIncludeInBuildCallback.PackageName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.IShouldIncludeInBuildCallback.PackageName.html"
source_sha256: b6cde22f6379627e08b898e29d3962cd16a6d0979bdc488255f6501293e4b3ca
---

**Method group is Obsolete**

# [IShouldIncludeInBuildCallback](PackageManager.IShouldIncludeInBuildCallback.md).PackageName

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
Obsolete 

public string PackageName;
```

### Description

The package name.

Name of the package associated with this instance. The build pipeline invokes the ShouldIncludeInBuild method once for each managed plugin in this package during a build.
This name must match the `name` attribute in the package manifest (package.json).
