---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.PackageInfo.FindForPackageName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.PackageInfo.FindForPackageName.html"
source_sha256: dc7c38ee027b015c007988e1b703fc0ca861f5c79318799de8456f784c775ad2
---

# [PackageInfo](PackageManager.PackageInfo.md).FindForPackageName

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public static PackageInfo FindForPackageName(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The package name to look for. |

### Returns

**PackageInfo**
The [PackageInfo](PackageManager.PackageInfo.md) instance describing the package, or null if there is no registered package with the given name.

### Description

Retrieves information about the package based on the name of that package.
