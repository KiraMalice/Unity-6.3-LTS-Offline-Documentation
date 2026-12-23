---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerTexture.GetContent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerTexture.GetContent.html"
source_sha256: 817162686f8ab220c7f20568a067eb165048712e169e34b2eb1d1caea6b878e8
---

# [DownloadHandlerTexture](Networking.DownloadHandlerTexture.md).GetContent

## Declaration

```csharp
public static Texture2D GetContent(Networking.UnityWebRequest www);
```

### Parameters

| Parameter | Description |
| --- | --- |
| www | A finished UnityWebRequest object with [DownloadHandlerTexture](Networking.DownloadHandlerTexture.md) attached. |

### Returns

**Texture2D**
The same as [DownloadHandlerTexture.texture](Networking.DownloadHandlerTexture-texture.md)

### Description

Returns the downloaded [Texture](Texture.md), or `null`.

A static function provided for convenience; equivalent to ((DownloadHandlerTexture)www.downloadHandler).texture.
