---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Requests.EmbedRequest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Requests.EmbedRequest.html"
source_sha256: 10d1662087173dad3b2f9d667d8c28313fe9543041d2b4cba379b351978a4ff3
---

# EmbedRequest

class in
UnityEditor.PackageManager.Requests

/

Inherits from:[PackageManager.Requests.Request\_1](PackageManager.Requests.Request_1.md)

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Represents an asynchronous request to embed a package inside a project.

The PackageManager [Client](PackageManager.Client.md) class returns an [EmbedRequest](PackageManager.Requests.EmbedRequest.md) instance when you call the [Client.Embed](PackageManager.Client.Embed.md) method to embed a package inside your project. Use this object to determine when the request is complete and to access the result.  
  
 Once the request is complete, you can retrieve the [PackageInfo](PackageManager.PackageInfo.md) instance from the Result property.

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [Error](PackageManager.Requests.Request.Error.md) | The error returned by the request, if any. |
| [IsCompleted](PackageManager.Requests.Request.IsCompleted.md) | Whether the request is complete. |
| [Status](PackageManager.Requests.Request.Status.md) | The request status. |
| [Result](PackageManager.Requests.Request_1.Result.md) | A property that provides access to the result of a completed Package Manager request operation. |
