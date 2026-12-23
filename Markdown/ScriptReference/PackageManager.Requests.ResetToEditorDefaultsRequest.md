---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Requests.ResetToEditorDefaultsRequest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Requests.ResetToEditorDefaultsRequest.html"
source_sha256: 2664ce9ef2a3975e05dac5bae96fa38b2f74f552ba0d59c90e92bf1aebc32db0
---

# ResetToEditorDefaultsRequest

class in
UnityEditor.PackageManager.Requests

/

Inherits from:[PackageManager.Requests.Request](PackageManager.Requests.Request.md)

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

Represents an asynchronous request to reset the project packages to the current Editor default configuration.

The PackageManager [Client](PackageManager.Client.md) class returns a ResetToEditorDefaultsRequest instance when you call the Client. ResetToEditorDefaultsRequest method to reset the packages in your project to the current Editor defaults. Use this object to determine when the request is complete.

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [Error](PackageManager.Requests.Request.Error.md) | The error returned by the request, if any. |
| [IsCompleted](PackageManager.Requests.Request.IsCompleted.md) | Whether the request is complete. |
| [Status](PackageManager.Requests.Request.Status.md) | The request status. |
