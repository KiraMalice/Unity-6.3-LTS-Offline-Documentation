---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Requests.ListRequest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Requests.ListRequest.html"
source_sha256: 9d8460c5f8f1326e737546512f9b1e91f0616b3bf4d9ef4a8e29561dbc33ec54
---

# ListRequest

class in
UnityEditor.PackageManager.Requests

/

Inherits from:[PackageManager.Requests.Request\_1](PackageManager.Requests.Request_1.md)

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Represents an asynchronous request to list the packages in the project.

The PackageManager [Client](PackageManager.Client.md) class returns a ListRequest instance when you call the [Client.List](PackageManager.Client.List.md) method to list the package dependencies of your project. Use this object to determine when the request is complete and to access the result.  
  
 After the request completes, you can retrieve the [PackageCollection](PackageManager.PackageCollection.md) instance from the Result property.

```csharp
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;
[ExecuteInEditMode]
public class ListRequestExample : MonoBehaviour
{
    ListRequest m_ListRequest;
    
    void Start()
    {
        Debug.Log("Listing packages...");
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

- [Client.List](PackageManager.Client.List.md)
- [PackageCollection](PackageManager.PackageCollection.md)
- [PackageInfo](PackageManager.PackageInfo.md)
- [Request<T0>](PackageManager.Requests.Request_1.md)

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [Error](PackageManager.Requests.Request.Error.md) | The error returned by the request, if any. |
| [IsCompleted](PackageManager.Requests.Request.IsCompleted.md) | Whether the request is complete. |
| [Status](PackageManager.Requests.Request.Status.md) | The request status. |
| [Result](PackageManager.Requests.Request_1.Result.md) | A property that provides access to the result of a completed Package Manager request operation. |
