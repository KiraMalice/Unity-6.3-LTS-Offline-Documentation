---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerAudioClip.GetContent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerAudioClip.GetContent.html"
source_sha256: 016a9a3815b35bc95a07ee8c2a345ec1bc5adc9606bb5f3a5e3285c40a87e3cc
---

# [DownloadHandlerAudioClip](Networking.DownloadHandlerAudioClip.md).GetContent

## Declaration

```csharp
public static AudioClip GetContent(Networking.UnityWebRequest www);
```

### Parameters

| Parameter | Description |
| --- | --- |
| www | A finished UnityWebRequest object with [DownloadHandlerAudioClip](Networking.DownloadHandlerAudioClip.md) attached. |

### Returns

**AudioClip**
The same as [DownloadHandlerAudioClip.audioClip](Networking.DownloadHandlerAudioClip-audioClip.md)

### Description

Returns the downloaded [AudioClip](AudioClip.md), or `null`.

A static function provided for convenience; equivalent to ((DownloadHandlerAudioClip)www.downloadHandler).audioClip.
