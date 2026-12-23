---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Requests.Request_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Requests.Request_1.html"
source_sha256: 71b078381166303c8b9c05ae469c852926a90b7ccd94dd9c0c4d6d740aee2230
---

# Request<T0>

class in
UnityEditor.PackageManager.Requests

/

Inherits from:[PackageManager.Requests.Request](PackageManager.Requests.Request.md)

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Tracks the state of an asynchronous Unity Package Manager (Upm) server operation that returns a non-empty response.

A generic base class for Package Manager operations that return a result of type T. This class extends the base Request class to provide type-safe access to operation results.  
  
**Notes:**

- Access `Result` only after checking `IsCompleted` and `Status`.
- Common type parameters include [PackageInfo](PackageManager.PackageInfo.md), [PackageCollection](PackageManager.PackageCollection.md), and [PackageInfo](PackageManager.PackageInfo.md)[].

```csharp
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;

[ExecuteInEditMode]
public class TypedRequestExample : MonoBehaviour
{
    Request<PackageInfo[]> m_GenericRequest;
    
    void Start()
    {
        Debug.Log("Searching packages with a typed request...");
        m_GenericRequest = Client.Search("com.unity.textmeshpro");
    }
    void Update()
    {
        if (m_GenericRequest != null && m_GenericRequest.IsCompleted)
        {
            if (m_GenericRequest.Status == StatusCode.Success)
            {
                var packages = m_GenericRequest.Result;
                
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
                Debug.LogError($"Search failed: {m_GenericRequest.Error.message}");
            }
            m_GenericRequest = null;
        }
    }
}
```

**Related information**

- [PackageInfo](PackageManager.PackageInfo.md)
- [Client](PackageManager.Client.md)
- [StatusCode](PackageManager.StatusCode.md)
- [Request](PackageManager.Requests.Request.md)

### Properties

| Property | Description |
| --- | --- |
| [Result](PackageManager.Requests.Request_1.Result.md) | A property that provides access to the result of a completed Package Manager request operation. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [Error](PackageManager.Requests.Request.Error.md) | The error returned by the request, if any. |
| [IsCompleted](PackageManager.Requests.Request.IsCompleted.md) | Whether the request is complete. |
| [Status](PackageManager.Requests.Request.Status.md) | The request status. |
