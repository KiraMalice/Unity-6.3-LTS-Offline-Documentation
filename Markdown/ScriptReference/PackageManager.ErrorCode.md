---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.ErrorCode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.ErrorCode.html"
source_sha256: 0f8aed5b7453fd60cc9b523214164bbb94f5734c472b00031419b1ba56ec6fab
---

# ErrorCode

enumeration

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

An enumeration that defines the specific types of errors that can occur during Package Manager operations.

**Notes:**

- Use `ErrorCode` in conjunction with [Error.message](PackageManager.Error-message.md) for detailed error information.
- Different operations can produce different error codes.

```csharp
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor.PackageManager.Requests;

[ExecuteInEditMode]
public class ErrorCodeExample : MonoBehaviour
{
    AddRequest m_AddRequest;
    
    void Start()
    {
        Debug.Log("Testing ErrorCode...");
        m_AddRequest = Client.Add("com.nonexistent.package");
    }
    void Update()
    {
        if (m_AddRequest != null && m_AddRequest.IsCompleted)
        {
            if (m_AddRequest.Status == StatusCode.Failure)
            {
                HandleError(m_AddRequest.Error);
            }
            m_AddRequest = null;
        }
    }
    
    void HandleError(Error error)
    {
        string userMessage = null;
        switch(error.errorCode)
        {
            case ErrorCode.NotFound:
                userMessage = $"Package not found: {error.message}";
                break;
            case ErrorCode.Conflict:
                userMessage = $"Package conflict detected: {error.message}";
                break;
            case ErrorCode.Forbidden:
                userMessage = $"Operation not permitted: {error.message}";
                break;
            case ErrorCode.Unknown:
                userMessage = $"Unknown error: {error.message}";
                break;
            case ErrorCode.InvalidParameter:
                userMessage = $"Invalid parameter: {error.message}";
                break;
            case ErrorCode.AggregateError:
                userMessage = $"One or multiple errors occurred: {error.message}";
                break;
			case ErrorCode.ConnectionError:
				userMessage = $"Network error occurred. Please check your internet connection or proxy settings.";
				break;
            default:
                userMessage = $"Unexpected error: {error.message}";
                break;
        };

        Debug.LogError(userMessage);
    }
}
```

**Related information**

- [Error](PackageManager.Error.md)
- [Client](PackageManager.Client.md)
- [StatusCode](PackageManager.StatusCode.md)
- [Request](PackageManager.Requests.Request.md)

### Properties

| Property | Description |
| --- | --- |
| [Unknown](PackageManager.ErrorCode.Unknown.md) | Operation resulted in an unknown error. |
| [NotFound](PackageManager.ErrorCode.NotFound.md) | A package required to fulfill the operation was not found. |
| [Forbidden](PackageManager.ErrorCode.Forbidden.md) | Operation was not allowed. |
| [InvalidParameter](PackageManager.ErrorCode.InvalidParameter.md) | Operation had invalid parameters. |
| [Conflict](PackageManager.ErrorCode.Conflict.md) | Conflicting package versions were found. |
| [AggregateError](PackageManager.ErrorCode.AggregateError.md) | One or more errors occurred during the operation. |
| [ConnectionError](PackageManager.ErrorCode.ConnectionError.md) | Network error occurred during the operation. |
