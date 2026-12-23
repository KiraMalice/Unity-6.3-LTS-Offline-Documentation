---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Client.Search.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Client.Search.html"
source_sha256: 1732b1fe8e0fc640fbef88bbb27c5930dd13edd58f968a9f6c0f795f6fae0ab6
---

# [Client](PackageManager.Client.md).Search

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public static PackageManager.Requests.SearchRequest Search(string packageIdOrName);
```

## Declaration

```csharp
public static PackageManager.Requests.SearchRequest Search(string packageIdOrName,
bool offlineMode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| packageIdOrName | The [name](../Manual/upm-manifestPkg.md#name.html) or ID of the package. `ArgumentException` is thrown if `packageIdOrName` is `null` or empty. |
| offlineMode | Specifies whether or not the Package Manager requests the latest information about the project's packages from the remote Unity package registry. When `offlineMode` is `true`, the [PackageInfo](PackageManager.PackageInfo.md) object returned by the Package Manager contains information obtained from the local package cache, which could be out of date. |

### Returns

**SearchRequest**
A [SearchRequest](PackageManager.Requests.SearchRequest.md) instance, which you can use to get the array of [PackageInfo](PackageManager.PackageInfo.md) objects representing the packages matching the search criteria from the `SearchRequest.Result` property.

### Description

Searches for packages in the Unity Package Registry. Returns a [SearchRequest](PackageManager.Requests.SearchRequest.md) object that provides access to matching packages.

This operation issues a request to the main Unity package registry.  
  
 `Search()` is an asynchronous operation. Before the operation is complete, you can use the `SearchRequest` instance to monitor the asynchronous operation.  
  
   
**Note:** Make sure any other Client operations complete before calling this method. For more information, refer to the note on the [Client](PackageManager.Client.md) class reference page.

```csharp
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;
[ExecuteInEditMode]
public class PackageManagerClientSearchExample : MonoBehaviour
{
    SearchRequest m_SearchRequest;
    
    void Start()
    {
        Debug.Log("Client.Search example...");
        m_SearchRequest = Client.Search("com.unity.textmeshpro");
    }
    void Update()
    {
        if (m_SearchRequest != null && m_SearchRequest.IsCompleted)
        {
            if (m_SearchRequest.Status == StatusCode.Success)
            {
                var packages = m_SearchRequest.Result;
                
                if (packages.Length > 0)
                {
                    var package = packages[0];
                    Debug.Log($"Found package: {package.name}" +
                        $"\nVersion: {package.version}" +
                        $"\nDescription: {package.description}");
                }
                else
                {
                    Debug.Log("No packages found");
                }
            }
            else
            {
                Debug.LogError($"Search failed: {m_SearchRequest.Error.message}");
            }
            m_SearchRequest = null;
        }
    }
}
```

**Related information**

- [SearchRequest](PackageManager.Requests.SearchRequest.md)
- [PackageInfo](PackageManager.PackageInfo.md)
- [Client](PackageManager.Client.md)
