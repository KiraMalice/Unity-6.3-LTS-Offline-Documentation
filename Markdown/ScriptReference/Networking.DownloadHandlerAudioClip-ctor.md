---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerAudioClip-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerAudioClip-ctor.html"
source_sha256: 23f9668eb2cf7882135f77dfc337b86dd59683f21d9db98af8b6b871d3585d02
---

# DownloadHandlerAudioClip Constructor

## Declaration

```csharp
public DownloadHandlerAudioClip(string url,
AudioType audioType);
```

## Declaration

```csharp
public DownloadHandlerAudioClip(Uri uri,
AudioType audioType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| url | The nominal (pre-redirect) URL at which the audio clip is located. |
| audioType | Value to set for [AudioClip](AudioClip.md) type. |
| uri | A System.Uri object identifying the audio clip resource. |

### Description

Constructor, specifies what kind of audio data is going to be downloaded.

The value in `audioType` will be used to parameterize the [AudioClip](AudioClip.md) when importing the downloaded audio data.
