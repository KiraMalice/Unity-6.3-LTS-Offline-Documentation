---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest.Head.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest.Head.html"
source_sha256: edd3018c250e14481a9ab95624118fc73c91a2919fb7f2501549ec852eb9ec86
---

# [UnityWebRequest](Networking.UnityWebRequest.md).Head

## Declaration

```csharp
public static Networking.UnityWebRequest Head(string uri);
```

## Declaration

```csharp
public static Networking.UnityWebRequest Head(Uri uri);
```

### Parameters

| Parameter | Description |
| --- | --- |
| uri | The URI to which to send a HTTP `HEAD` request. |

### Returns

**UnityWebRequest**
A UnityWebRequest configured to transmit a HTTP `HEAD` request.

### Description

Creates a UnityWebRequest configured to send a HTTP `HEAD` request.

This method creates a UnityWebRequest, sets the verb to `HEAD` and sets the target URL to the string argument `uri`. It sets no custom flags or headers.  
  
This method attaches no [DownloadHandler](Networking.DownloadHandler.md) or [UploadHandler](Networking.UploadHandler.md) to the [UnityWebRequest](Networking.UnityWebRequest.md).
