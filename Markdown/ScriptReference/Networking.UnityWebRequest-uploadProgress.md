---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest-uploadProgress.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest-uploadProgress.html"
source_sha256: 12b7e5483e4373bc1f419996b022687ed3aa396594f9625e0660f739a2c28751
---

# [UnityWebRequest](Networking.UnityWebRequest.md).uploadProgress

## Declaration

```csharp
public float uploadProgress;
```

### Description

Returns a floating-point value between 0.0 and 1.0, indicating the progress of uploading body data to the server.

If the [UnityWebRequest](Networking.UnityWebRequest.md) is complete (either a success or a system error), this property will always return 1. If the [UnityWebRequest](Networking.UnityWebRequest.md) is still communicating with the remote server, and [uploadHandler](Networking.UnityWebRequest-uploadHandler.md) is `null`, this property will return zero. If [Send](Networking.UnityWebRequest.Send.md) has not yet been called, this property will return -1.
