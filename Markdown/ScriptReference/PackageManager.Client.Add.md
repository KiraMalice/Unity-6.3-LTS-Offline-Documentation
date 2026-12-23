---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Client.Add.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Client.Add.html"
source_sha256: 9face214414e60aeeea9a3681803917e2e26e45de3038d7cd98d36f6cdf80bff
---

# [Client](PackageManager.Client.md).Add

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public static PackageManager.Requests.AddRequest Add(string identifier);
```

### Parameters

| Parameter | Description |
| --- | --- |
| identifier | A string representing the package to be added:    - To install a specific version of a package, use a package identifier ("name@version"). This is the only way to install a [pre-release](../Manual/pack-preview.md) version.  - To install the latest compatible ([released](../Manual/pack-safe.md)) version of a package, specify only the package [name](../Manual/upm-manifestPkg.md).  - To install a git package, specify a [git url](../Manual/upm-git.md).  - To install a [local](../Manual/upm-localpath.md) package, specify a value in the format "file:/path/to/package/folder".  - To install a [local tarball](../Manual/upm-localpath.md) package, specify a value in the format "file:/path/to/package-file.tgz".    `ArgumentException` is thrown if `identifier` is `null` or empty. |

### Returns

**AddRequest**
An [AddRequest](PackageManager.Requests.AddRequest.md) instance, which you can use to get the [PackageInfo](PackageManager.PackageInfo.md) representing the package that was added to the project from the `AddRequest.Result` property.

### Description

Adds a package dependency to the project. Requesting a new or different dependency often leads to changing installed packages, but only after the Package Manager constructs a dependency graph to solve any version conflicts.

`Add()` is an asynchronous operation. Before the operation is complete, you can use the `AddRequest` instance to monitor the asynchronous operation.  
  
**Note:** Make sure any other Client operations complete before calling this method. For more information, refer to the note on the [Client](PackageManager.Client.md) class reference page.  
  
For more information, refer to [Dependency and resolution](../Manual/upm-dependencies.md).

```csharp
using System;
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;
[ExecuteInEditMode]
public class PackageManagerClientAddExample : MonoBehaviour
{
    AddRequest m_AddRequest;
    const string k_ValidPackageName = "com.unity.textmeshpro";
    
    void Start()
    {
        Debug.Log("Adding a package via Client.Add...");
        m_AddRequest = Client.Add(k_ValidPackageName);
    }
    void Update()
    {
        if (m_AddRequest != null)
        {
            switch (m_AddRequest.Status)
            {
                case StatusCode.InProgress:
                    Debug.Log("Operation in progress...");
                    return;
                    
                case StatusCode.Success:
                    Debug.Log($"Successfully installed {k_ValidPackageName}");
                    m_AddRequest = null;
                    break;
                    
                case StatusCode.Failure:
                    Debug.LogError($"Operation failed: {m_AddRequest.Error.message}");
                    m_AddRequest = null;
                    break;
            }
        }
    }
}
```
