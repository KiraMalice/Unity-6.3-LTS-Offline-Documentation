---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerBuffer.GetContent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerBuffer.GetContent.html"
source_sha256: ecd85d7a5d288ae07a559f232502e9ad2a244a0c528d43d6a5560262a1893135
---

# [DownloadHandlerBuffer](Networking.DownloadHandlerBuffer.md).GetContent

## Declaration

```csharp
public static string GetContent(Networking.UnityWebRequest www);
```

### Parameters

| Parameter | Description |
| --- | --- |
| www | A finished UnityWebRequest object with [DownloadHandlerBuffer](Networking.DownloadHandlerBuffer.md) attached. |

### Returns

**string**
The same as DownloadHandlerBuffer.text

### Description

Returns a copy of the native-memory buffer interpreted as a UTF8 string.

A static function provided for convenience; equivalent to ((DownloadHandlerBuffer)www.downloadHandler).text.
