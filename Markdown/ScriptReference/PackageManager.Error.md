---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Error.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Error.html"
source_sha256: dd31eedf7e9c9c9391e5e048ebe645f9568f589d0684aded3b726223b8959a26
---

# Error

class in
UnityEditor.PackageManager

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Contains information about errors that occur during Package Manager operations, including the error message and error code.

Common error codes include:

- NotFound: The requested package was not found.
- InvalidParameter: An invalid parameter was provided.
- Conflict: A conflict occurred during the operation.
- Unknown: An unspecified error occurred.

```csharp
using System;
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;

[ExecuteInEditMode]
public class PackageManagerErrorExample : MonoBehaviour
{
    AddRequest m_AddRequest;
    const string k_InvalidPackageName = "this is not a proper package name";
    
    void Start()
    {
        Debug.Log("Create error condition during Package Manager request...");
        m_AddRequest = Client.Add(k_InvalidPackageName);
    }

    void Update()
    {
        if (m_AddRequest != null && m_AddRequest.IsCompleted)
        {
            if (m_AddRequest.Status == StatusCode.Failure)
            {
                HandleError(m_AddRequest.Error);
            }
            else
            {
                Debug.Log($"Successfully installed {k_InvalidPackageName}");
            }

            m_AddRequest = null;
        }
    }
    
    void HandleError(Error error)
    {
        switch (error.errorCode)
        {
            case ErrorCode.NotFound:
                Debug.LogError($"Package not found: {error.message}");
                break;
                
            case ErrorCode.InvalidParameter:
                Debug.LogError($"Invalid parameter: {error.message}");
                break;
                
            case ErrorCode.Conflict:
                Debug.LogError($"Package conflict: {error.message}");
                break;
                
            default:
                Debug.LogError($"Package operation failed: {error.message}");
                break;
        }
    }
}
```

**Related information**

- [Client](PackageManager.Client.md)
- [StatusCode](PackageManager.StatusCode.md)
- [Request](PackageManager.Requests.Request.md)

### Properties

| Property | Description |
| --- | --- |
| [errorCode](PackageManager.Error-errorCode.md) | Numerical error code. |
| [message](PackageManager.Error-message.md) | Error message or description. |
