---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Requests.Request.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Requests.Request.html"
source_sha256: 77c4f3f0d5c652e50ae08a808551004bf83db189957e36bf033a80d582547a57
---

# Request

class in
UnityEditor.PackageManager.Requests

  

Implements interfaces:[ISerializationCallbackReceiver](ISerializationCallbackReceiver.md)

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Base class for all Package Manager asynchronous operations. Use this class to track the status and results of package operations, such as adding, removing, or updating packages.

- All [Client](PackageManager.Client.md) (such as [Client.Add](PackageManager.Client.Add.md), [Client.Remove](PackageManager.Client.Remove.md), and [Client.List](PackageManager.Client.List.md)) return an object derived from the Request class.
- Check the `IsCompleted` property to know when the operation is done.
- Always check the `Status` property of the `Request` for a [StatusCode](PackageManager.StatusCode.md) of `Success` before accessing results to make sure the operation was successful.

```csharp
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;

[ExecuteInEditMode]
public class RequestExample : MonoBehaviour
{
    ListRequest m_Request;
    
    void Start()
    {
        Debug.Log("Requesting packages list...");
        m_Request = Client.List();
    }

    void Update()
    {
        if (m_Request != null && m_Request.IsCompleted)
        {
            if (m_Request.Status == StatusCode.Success)
            {
                foreach (var package in m_Request.Result)
                {
                    Debug.Log($"Package: {package.name} ({package.version})");
                }
            }
            else
            {
                Debug.Log($"Package list request failed: {m_Request.Error}");
            }
            m_Request = null;
        }
    }
}
```

**Related information**

- [Client](PackageManager.Client.md)
- [PackageInfo](PackageManager.PackageInfo.md)
- [Error](PackageManager.Error.md)
- [StatusCode](PackageManager.StatusCode.md)

### Properties

| Property | Description |
| --- | --- |
| [Error](PackageManager.Requests.Request.Error.md) | The error returned by the request, if any. |
| [IsCompleted](PackageManager.Requests.Request.IsCompleted.md) | Whether the request is complete. |
| [Status](PackageManager.Requests.Request.Status.md) | The request status. |
