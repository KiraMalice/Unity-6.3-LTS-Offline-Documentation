---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Requests.RemoveRequest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Requests.RemoveRequest.html"
source_sha256: c35890cea14cbf0f0814bd9bc6d8cd892a543ef4f20c55f9f4163e75f911d30f
---

# RemoveRequest

class in
UnityEditor.PackageManager.Requests

/

Inherits from:[PackageManager.Requests.Request](PackageManager.Requests.Request.md)

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Represents an asynchronous request to remove a package from the project.

The PackageManager [Client](PackageManager.Client.md) class returns a RemoveRequest instance when you call the [Client.Remove](PackageManager.Client.Remove.md) method to remove a package from your project. Use this object to determine when the request is complete.

### Properties

| Property | Description |
| --- | --- |
| [PackageIdOrName](PackageManager.Requests.RemoveRequest.PackageIdOrName.md) | The package being removed by this request. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [Error](PackageManager.Requests.Request.Error.md) | The error returned by the request, if any. |
| [IsCompleted](PackageManager.Requests.Request.IsCompleted.md) | Whether the request is complete. |
| [Status](PackageManager.Requests.Request.Status.md) | The request status. |
