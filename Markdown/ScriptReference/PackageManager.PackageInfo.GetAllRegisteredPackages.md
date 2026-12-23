---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.PackageInfo.GetAllRegisteredPackages.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.PackageInfo.GetAllRegisteredPackages.html"
source_sha256: d4702a7b4b6e3e97e7e21a2f1b50f8ae5962a8e245f80da1f3dba6c6a28d60a7
---

# [PackageInfo](PackageManager.PackageInfo.md).GetAllRegisteredPackages

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public static PackageInfo[] GetAllRegisteredPackages();
```

### Returns

**PackageInfo[]**
The array of [PackageInfo](PackageManager.PackageInfo.md) instances describing each package.

### Description

Retrieves information about all packages that are currently loaded.

- The results include all packages in the current project, regardless of the package source.
- This method returns cached information, which might not reflect recent changes.
- This method is more efficient than [Client.List](PackageManager.Client.List.md) for quick package checks.

```csharp
using UnityEngine;
using UnityEditor.PackageManager;
[ExecuteInEditMode]
public class PackageManagerRegisteredExample : MonoBehaviour
{
    void Start()
    {
        Debug.Log("GetAllRegisteredPackages example...");
        ListRegisteredPackages();
    }

    void ListRegisteredPackages()
    {
        PackageInfo[] packages = PackageInfo.GetAllRegisteredPackages();

        Debug.Log($"Found {packages.Length} registered packages:");

        foreach (var package in packages)
        {
            Debug.Log($"- {package.name}" +
                $"\n  Version: {package.version}" +
                $"\n  Source: {package.source}");
        }
    }
}
```

**Related information**

- [Client.List](PackageManager.Client.List.md)
- [PackageSource](PackageManager.PackageSource.md)
- [PackageInfo](PackageManager.PackageInfo.md)
