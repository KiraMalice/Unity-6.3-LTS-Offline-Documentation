---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Requests.AddRequest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Requests.AddRequest.html"
source_sha256: 877e6e2274b17180486110771ff03ffef317234fe4341b3809e625c695979843
---

# AddRequest

class in
UnityEditor.PackageManager.Requests

/

Inherits from:[PackageManager.Requests.Request\_1](PackageManager.Requests.Request_1.md)

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Represents an asynchronous request to add a package to the project.

The PackageManager [Client](PackageManager.Client.md) class returns an AddRequest instance when you call the [Client.Add](PackageManager.Client.Add.md) method to add a package to your project. Use this object to determine when the request is complete and to access the result.  
  
 Once the request comsplete, you can retrieve the [PackageInfo](PackageManager.PackageInfo.md) instance from the Result property.

```csharp
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;
[ExecuteInEditMode]
public class PackageManagerAddExample : MonoBehaviour
{
    AddRequest m_AddRequest;
    
    void Start()
    {
        Debug.Log("Client.Add example...");
        m_AddRequest = Client.Add("com.unity.textmeshpro");
    }

    void Update()
    {
        if (m_AddRequest != null && m_AddRequest.IsCompleted)
        {
            if (m_AddRequest.Status == StatusCode.Success)
            {
                var package = m_AddRequest.Result;
                Debug.Log($"Added package: {package.name}" +
                    $"\nVersion: {package.version}" +
                    $"\nDisplay name: {package.displayName}");
            }
            else
            {
                Debug.LogError($"Add failed: {m_AddRequest.Error.message}");
            }
            m_AddRequest = null;
        }
    }
}
```

**Related information**

- [Client.Add](PackageManager.Client.Add.md)
- [PackageCollection](PackageManager.PackageCollection.md)
- [Request<T0>](PackageManager.Requests.Request_1.md)
- [PackageInfo](PackageManager.PackageInfo.md)

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [Error](PackageManager.Requests.Request.Error.md) | The error returned by the request, if any. |
| [IsCompleted](PackageManager.Requests.Request.IsCompleted.md) | Whether the request is complete. |
| [Status](PackageManager.Requests.Request.Status.md) | The request status. |
| [Result](PackageManager.Requests.Request_1.Result.md) | A property that provides access to the result of a completed Package Manager request operation. |
