---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.StatusCode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.StatusCode.html"
source_sha256: a5a2ee35134b0ff6ae0e3f73b4b5ce2bea17de9880044f589ce759deb10aca2c
---

# StatusCode

enumeration

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

This enumeration represents the status of a Package Manager operation.

- Always check the status code before accessing operation results.
- When status is `Failure`, examine the [Error](PackageManager.Error.md) property for details.
- Operations remain `InProgress` until the `IsCompleted` property is `true`.

```csharp
using System;
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;

[ExecuteInEditMode]
public class PackageManagerStatusCodeExample : MonoBehaviour
{
    AddRequest m_AddRequest;
    const string k_ValidPackageName = "com.unity.textmeshpro";
    
    void Start()
    {
        Debug.Log("Checking StatusCode during a request...");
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

**Related information**

- [Client](PackageManager.Client.md)
- [Error](PackageManager.Error.md)
- [Request](PackageManager.Requests.Request.md)

### Properties

| Property | Description |
| --- | --- |
| [InProgress](PackageManager.StatusCode.InProgress.md) | Package manager operation is in progress. |
| [Success](PackageManager.StatusCode.Success.md) | Package manager operation completed successfully. |
| [Failure](PackageManager.StatusCode.Failure.md) | Package manager operation failed. |
