---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.PackageInfo.FindForAssembly.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.PackageInfo.FindForAssembly.html"
source_sha256: 887250a28eb0fece484df87c9eec24f4cfff4dc7e5046492e8ea93cffac97a9b
---

# [PackageInfo](PackageManager.PackageInfo.md).FindForAssembly

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public static PackageInfo FindForAssembly(Compilation.Assembly assembly);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assembly | The assembly. |

### Returns

**PackageInfo**
The [PackageInfo](PackageManager.PackageInfo.md) instance describing the package, or null if the assembly or its assembly definition is not in a package.

### Description

Retrieves information about the package containing an assembly, or the assembly definition used to build that assembly.
