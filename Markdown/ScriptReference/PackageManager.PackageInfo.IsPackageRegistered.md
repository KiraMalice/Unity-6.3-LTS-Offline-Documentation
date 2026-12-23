---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.PackageInfo.IsPackageRegistered.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.PackageInfo.IsPackageRegistered.html"
source_sha256: 8ba2ff88be73604ed03443b619c5e32c122771a0df88c45491ba2b969e182a9c
---

# [PackageInfo](PackageManager.PackageInfo.md).IsPackageRegistered

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public static bool IsPackageRegistered(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the package to look for. |

### Returns

**bool**
Returns true if the named package is registered.

### Description

Checks if a specific package is registered with the UnityEditor.AssetDatabase.
