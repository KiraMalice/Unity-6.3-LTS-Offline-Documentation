---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Client.Remove.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Client.Remove.html"
source_sha256: ce28e9bb87d65936e22d50de935366a68025b44ed0e9141bdb730368c7243184
---

# [Client](PackageManager.Client.md).Remove

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public static PackageManager.Requests.RemoveRequest Remove(string packageName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| packageName | The name of the package to remove from the project. `ArgumentException` is thrown if `packageName` is `null` or empty. |

### Returns

**RemoveRequest**
A [RemoveRequest](PackageManager.Requests.RemoveRequest.md) instance, which you can use to get the success or failure of the Remove operation.

### Description

Removes a package dependency from the project. Removing a dependency often leads to changing installed packages, but only after the Package Manager constructs a dependency graph to solve any version conflicts.

`Remove()` is an asynchronous operation. Before the operation completes, you can use the `RemoveRequest` instance to monitor the asynchronous operation.  
  
**Note:** Make sure any other Client operations have completed before calling this method. For more information, refer to the note on the [Client](PackageManager.Client.md) class reference page.  
  
 For more information, refer to [Dependency and resolution](../Manual/upm-dependencies.md).

```csharp
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;
[ExecuteInEditMode]
public class PackageManagerClientRemoveExample : MonoBehaviour
{
    RemoveRequest m_RemoveRequest;
    
    void Start()
    {
        Debug.Log("Client.Remove example...");
        m_RemoveRequest = Client.Remove("com.unity.textmeshpro");
    }

    void Update()
    {
        if (m_RemoveRequest != null && m_RemoveRequest.IsCompleted)
        {
            if (m_RemoveRequest.Status == StatusCode.Success)
            {
                Debug.Log("Package removed successfully");
            }
            else
            {
                Debug.LogError($"Remove failed: {m_RemoveRequest.Error.message}");
            }
            m_RemoveRequest = null;
        }
    }
}
```
