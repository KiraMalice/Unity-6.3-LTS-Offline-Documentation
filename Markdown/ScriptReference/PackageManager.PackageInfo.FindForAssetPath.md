---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.PackageInfo.FindForAssetPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.PackageInfo.FindForAssetPath.html"
source_sha256: fa404d9a4d2af3f85e10e9945ae0e897d70f766be58900ec60cfea8575657e4e
---

# [PackageInfo](PackageManager.PackageInfo.md).FindForAssetPath

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public static PackageInfo FindForAssetPath(string assetPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPath | The project-relative path to the asset (for example, "Packages/com.company.mypackage/Scripts/MyScript.cs"). |

### Returns

**PackageInfo**
The [PackageInfo](PackageManager.PackageInfo.md) instance describing the package, or null if the asset is not in a package.

### Description

Retrieves information about the package containing an asset based on the path of that asset.

This method works for assets residing inside the 'Packages/' folder and belonging to the following package types:

- Embedded packages
- Registry packages
- Git packages
- Local packages
- Built-in packages

This method doesn't work for assets inside the 'Assets/' folder (such as imported Asset Store packages or project-specific assets).

```csharp
using UnityEditor;
using UnityEngine;
using PackageInfo = UnityEditor.PackageManager.PackageInfo;

public class FindPackageForAssetExample
{
    [MenuItem("Tools/Find Package For Asset Example")]
    public static void RunExample()
    {
        string assetPath = "Packages/com.unity.modules.physics/Physics.cs"; // Change as needed
        PackageInfo info = PackageInfo.FindForAssetPath(assetPath);

        if (info != null)
        {
            Debug.Log($"Asset '{assetPath}' is part of package: {info.name} ({info.source})");
            Debug.Log($"Display Name: {info.displayName}");
            Debug.Log($"Version: {info.version}");
        }
        else
        {
            Debug.Log($"Asset '{assetPath}' is not part of any package.");
        }
    }
}
```
