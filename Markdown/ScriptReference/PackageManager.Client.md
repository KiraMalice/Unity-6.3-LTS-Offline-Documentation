---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Client.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Client.html"
source_sha256: 45e3350fd31f74542e257886da5a89d4e1d6ced715c272edfe6d81d838fae5c8
---

# Client

class in
UnityEditor.PackageManager

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Use the Unity Package Manager Client class to manage the packages used in a project.

**Note:** You can call the Client methods only in sequence. If you try to add or remove multiple packages at the same time, the outcome is nondeterministic. For example, if you call the [Remove](PackageManager.Client.Remove.md) method on a package while a `Remove` operation is already in progress or queued, your call might overwrite the current operation and handle only the latest `Remove` operation.

```csharp
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;
[ExecuteInEditMode]
public class PackageManagerClientExample : MonoBehaviour
{
    ListRequest m_ListRequest;
    
    void Start()
    {
        Debug.Log("Listing packages with package manager client...");
        m_ListRequest = Client.List();
    }
    void Update()
    {
        if (m_ListRequest != null && m_ListRequest.IsCompleted)
        {
            if (m_ListRequest.Status == StatusCode.Success)
            {
                foreach (var package in m_ListRequest.Result)
                {
                    Debug.Log($"{package.name}");
                }
            }
            else
            {
                Debug.Log($"Package list request failed: {m_ListRequest.Error}");
            }
            m_ListRequest = null;
        }
    }
}
```

**Related information**

- [PackageInfo](PackageManager.PackageInfo.md)
- [Request](PackageManager.Requests.Request.md)
- [Error](PackageManager.Error.md)
- [StatusCode](PackageManager.StatusCode.md)

### Static Properties

| Property | Description |
| --- | --- |
| [LogLevel](PackageManager.Client.LogLevel.md) | Gets or sets the log level that the Package Manager uses when logging to the Editor.log and upm.log files. Defaults to LogLevel.Info. |

### Static Methods

| Method | Description |
| --- | --- |
| [Add](PackageManager.Client.Add.md) | Adds a package dependency to the project. Requesting a new or different dependency often leads to changing installed packages, but only after the Package Manager constructs a dependency graph to solve any version conflicts. |
| [AddAndRemove](PackageManager.Client.AddAndRemove.md) | Adds package dependencies to the project and removes package dependencies from the project. Requesting different dependencies often leads to changing installed packages, but only after the Package Manager constructs a dependency graph to solve any version conflicts. For more information, see Dependency and resolution. Calling this function is much more efficient than calling the Add and Remove functions several times because for this function, the Package Manager only has to solve the dependency list once, instead of constructing a new dependency graph after each call. |
| [ClearCache](PackageManager.Client.ClearCache.md) | Empties the package cache. |
| [Embed](PackageManager.Client.Embed.md) | Embeds a package inside the project. |
| [List](PackageManager.Client.List.md) | Lists the packages the project depends on. |
| [Pack](PackageManager.Client.Pack.md) | Creates a GZip tarball file from a package folder. The format and content of the file is the same as if the package was published to a package registry. |
| [Remove](PackageManager.Client.Remove.md) | Removes a package dependency from the project. Removing a dependency often leads to changing installed packages, but only after the Package Manager constructs a dependency graph to solve any version conflicts. |
| [Resolve](PackageManager.Client.Resolve.md) | Forces the Package Manager to resolve the project's packages, reinstalling any altered or missing package and removing extraneous packages. |
| [Search](PackageManager.Client.Search.md) | Searches for packages in the Unity Package Registry. Returns a SearchRequest object that provides access to matching packages. |
| [SearchAll](PackageManager.Client.SearchAll.md) | Searches for all discoverable packages compatible with the current Unity version. |
