---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerTexture-texture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerTexture-texture.html"
source_sha256: 5ff85d89dc303171bd0d0a693ecf26c43733c9314eb8caba1f490f2c603d4a0b
---

# [DownloadHandlerTexture](Networking.DownloadHandlerTexture.md).texture

## Declaration

```csharp
public Texture2D texture;
```

### Description

Returns the downloaded [Texture](Texture.md), or `null`. (Read Only)

This property returns a [Texture](Texture.md) object. If Unity was unable to decode the downloaded data, or has not yet finished decompressing/decoding the downloaded data, this property will return `null`.  
  
If all data has not yet been downloaded, accessing this property will throw an [InvalidOperationException](http://msdn.microsoft.com/en-us/library/system.invalidoperationexception).  
  
*Note:* This property will return a reference to the *same* [Texture](Texture.md) object on every call. Accessing this property causes no additional memory allocation.
