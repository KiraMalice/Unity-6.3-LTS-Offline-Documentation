---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Requests.PackRequest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Requests.PackRequest.html"
source_sha256: c911c7eb936003390d46426f51a706218e3a60d4fcf50b30e1d2401852bfff36
---

# PackRequest

class in
UnityEditor.PackageManager.Requests

/

Inherits from:[PackageManager.Requests.Request\_1](PackageManager.Requests.Request_1.md)

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Represents an asynchronous request to pack a package folder.

The PackageManager [Client](PackageManager.Client.md) class returns a [PackRequest](PackageManager.Requests.PackRequest.md) instance when you call the [Client.Pack](PackageManager.Client.Pack.md) method. Use this object to determine when the request is complete and to access the result.  
  
 Once the request is complete, you can retrieve the PackageOperationResult instance from the Result property.

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [Error](PackageManager.Requests.Request.Error.md) | The error returned by the request, if any. |
| [IsCompleted](PackageManager.Requests.Request.IsCompleted.md) | Whether the request is complete. |
| [Status](PackageManager.Requests.Request.Status.md) | The request status. |
| [Result](PackageManager.Requests.Request_1.Result.md) | A property that provides access to the result of a completed Package Manager request operation. |
