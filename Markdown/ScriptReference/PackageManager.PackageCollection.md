---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.PackageCollection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.PackageCollection.html"
source_sha256: f8520c82aff9261f23e7b61d7d7c156184f55c94d318b6384422844aa50f776d
---

# PackageCollection

class in
UnityEditor.PackageManager

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

A collection class that represents all packages in a Unity project, providing enumeration and error handling capabilities for package management operations.

Implements IEnumerable <[PackageInfo](PackageManager.PackageInfo.md)> interface.  
  
The PackageCollection class serves as a container for [PackageInfo](PackageManager.PackageInfo.md) objects representing all packages in a Unity project.
PackageCollection information is typically obtained as the result of a [Client.List](PackageManager.Client.List.md)() operation. Use the PackageCollection to iterate through packages and check for collection-level errors that might occur during package resolution.

```csharp
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;
using UnityEngine;

public class PackageExample 
{
    void ListAllPackages()
    {
        ListRequest request = Client.List();
        
        while(!request.IsCompleted) {}

        if (request.Status == StatusCode.Success)
        {
            PackageCollection packages = request.Result;
            
            // Check for collection-level errors
            if (packages.error != null)
            {
                Debug.LogError($"Collection error: {packages.error}");
                return;
            }

            // Enumerate through packages
            foreach (PackageInfo package in packages)
            {
                Debug.Log($"Found package: {package.name} @ {package.version}");
            }
        }
    }
}
```

**Remarks**

- After the PackageCollection is created, it's immutable.
- Package enumeration order isn't guaranteed.
- Collection-level errors indicate issues with the overall package resolution, not with individual packages.
- The collection can contain direct dependencies and transitive dependencies.
- Use in conjunction with [Client.List](PackageManager.Client.List.md)() to get an up-to-date view of project packages.

**Related information**

- [PackageInfo](PackageManager.PackageInfo.md)
- [Client.List](PackageManager.Client.List.md)
- [ListRequest](PackageManager.Requests.ListRequest.md)

### Properties

| Property | Description |
| --- | --- |
| [error](PackageManager.PackageCollection-error.md) | The error associated with the package collection. |
