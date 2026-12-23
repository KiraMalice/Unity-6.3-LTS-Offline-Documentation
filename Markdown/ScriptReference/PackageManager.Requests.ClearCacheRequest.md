---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Requests.ClearCacheRequest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Requests.ClearCacheRequest.html"
source_sha256: 390466e62b6f38e22ffdb6ea685651b24f0a25d65868492386ace5b3626256c5
---

# ClearCacheRequest

class in
UnityEditor.PackageManager.Requests

/

Inherits from:[PackageManager.Requests.Request](PackageManager.Requests.Request.md)

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Represents an asynchronous request to clear the global package cache on the disk.

The PackageManager [Client](PackageManager.Client.md) class returns a ClearCacheRequest instance when you call the [Client.ClearCache](PackageManager.Client.ClearCache.md) method to empty the global package cache. Use this object to determine when the request is complete and if it succeeded.

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [Error](PackageManager.Requests.Request.Error.md) | The error returned by the request, if any. |
| [IsCompleted](PackageManager.Requests.Request.IsCompleted.md) | Whether the request is complete. |
| [Status](PackageManager.Requests.Request.Status.md) | The request status. |
