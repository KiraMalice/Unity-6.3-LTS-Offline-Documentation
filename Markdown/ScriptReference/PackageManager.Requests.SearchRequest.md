---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Requests.SearchRequest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Requests.SearchRequest.html"
source_sha256: 318ee72ab7f762e6e398ae80ea9eacbcba5e16b3dd6143ff4bf6a9fd6c0f62ce
---

# SearchRequest

class in
UnityEditor.PackageManager.Requests

/

Inherits from:[PackageManager.Requests.Request\_1](PackageManager.Requests.Request_1.md)

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Represents an asynchronous request to find a package.

The PackageManager [Client](PackageManager.Client.md) class returns a SearchRequest instance when you call the [Client.Search](PackageManager.Client.Search.md) method to find a package or the [Client.SearchAll](PackageManager.Client.SearchAll.md) method to find all discoverable packages. Use this object to determine when the request is complete and to access the result.  
  
 After the request completes, you can retrieve the array of [PackageInfo](PackageManager.PackageInfo.md) instances from the Result property.

```csharp
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;
[ExecuteInEditMode]
public class PackageManagerSearchExample : MonoBehaviour
{
    SearchRequest m_SearchRequest;
    
    void Start()
    {
        Debug.Log("SearchRequest example...");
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

- [Client.Search](PackageManager.Client.Search.md)
- [PackageCollection](PackageManager.PackageCollection.md)
- [Request<T0>](PackageManager.Requests.Request_1.md)
- [PackageInfo](PackageManager.PackageInfo.md)

### Properties

| Property | Description |
| --- | --- |
| [PackageIdOrName](PackageManager.Requests.SearchRequest.PackageIdOrName.md) | The package id or name used in this search operation. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [Error](PackageManager.Requests.Request.Error.md) | The error returned by the request, if any. |
| [IsCompleted](PackageManager.Requests.Request.IsCompleted.md) | Whether the request is complete. |
| [Status](PackageManager.Requests.Request.Status.md) | The request status. |
| [Result](PackageManager.Requests.Request_1.Result.md) | A property that provides access to the result of a completed Package Manager request operation. |
