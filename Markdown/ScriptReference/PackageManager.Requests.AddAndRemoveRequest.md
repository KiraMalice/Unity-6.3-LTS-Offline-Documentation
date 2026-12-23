---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Requests.AddAndRemoveRequest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Requests.AddAndRemoveRequest.html"
source_sha256: 8abe1afc9483bef3947bf68175818f4d86b57c89df6a554f6566e08148471b2a
---

# AddAndRemoveRequest

class in
UnityEditor.PackageManager.Requests

/

Inherits from:[PackageManager.Requests.Request\_1](PackageManager.Requests.Request_1.md)

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Represents an asynchronous request to add package dependencies to the project, remove package dependencies from the project, or both.

The PackageManager [Client](PackageManager.Client.md) class returns an AddAndRemoveRequest instance when you call the [Client.AddAndRemove](PackageManager.Client.AddAndRemove.md) method to add or remove package dependencies in the project. Use this object to determine when the request is complete and to access the result.  
  
 After the request completes, you can retrieve the [PackageCollection](PackageManager.PackageCollection.md) instance from the Result property.

```csharp
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;
[ExecuteInEditMode]
public class PackageManagerAddRemoveExample : MonoBehaviour
{
    AddAndRemoveRequest m_Request;
    
    void Start()
    {
        Debug.Log("Client.AddAndRemove example...");
        
        var packagesToAdd = new[] 
        { 
            "com.unity.textmeshpro",
            "com.unity.inputsystem"
        };
        
        var packagesToRemove = new[] 
        { 
            "com.unity.timeline" 
        };
        
        m_Request = Client.AddAndRemove(packagesToAdd, packagesToRemove);
    }

    void Update()
    {
        if (m_Request != null && m_Request.IsCompleted)
        {
            if (m_Request.Status == StatusCode.Success)
            {
                Debug.Log("Packages updated successfully:");
            }
            else
            {
                Debug.LogError($"Operation failed: {m_Request.Error.message}");
            }
            m_Request = null;
        }
    }
}
```

**Related information**

- [Client.AddAndRemove](PackageManager.Client.AddAndRemove.md)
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
