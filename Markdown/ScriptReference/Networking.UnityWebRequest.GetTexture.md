---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest.GetTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest.GetTexture.html"
source_sha256: 395181c17338e3dd81bd8f8389a168e4dd274aa7ea15537267fe3fec31293252
---

**Removed**

# [UnityWebRequest](Networking.UnityWebRequest.md).GetTexture

## Declaration

```csharp
Obsolete 


public static Networking.UnityWebRequest GetTexture(string uri);
```

## Declaration

```csharp
Obsolete 


public static Networking.UnityWebRequest GetTexture(string uri,
bool nonReadable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| uri | The URI of the image to download. |
| nonReadable | If true, the texture's raw data will not be accessible to script. This can conserve memory. Default: `false`. |

### Returns

**UnityWebRequest**
A [UnityWebRequest](Networking.UnityWebRequest.md) properly configured to download an image and convert it to a [Texture](Texture.md).

### Description

Creates a [UnityWebRequest](Networking.UnityWebRequest.md) intended to download an image via HTTP GET and create a [Texture](Texture.md) based on the retrieved data.

**Obsolete** - instead use [UnityWebRequestTexture.GetTexture](Networking.UnityWebRequestTexture.GetTexture.md).  
  
This method creates a [UnityWebRequest](Networking.UnityWebRequest.md) and sets the target URL to the string `uri` argument. This method sets no other flags or custom headers.  
  
This method attaches a [DownloadHandlerTexture](Networking.DownloadHandlerTexture.md) object to the [UnityWebRequest](Networking.UnityWebRequest.md). [DownloadHandlerTexture](Networking.DownloadHandlerTexture.md) is a specialized [DownloadHandler](Networking.DownloadHandler.md) which is optimized for storing images which are to be used as textures in the Unity Engine. Using this class significantly reduces memory reallocation compared to downloading raw bytes and creating a texture manually in script. In addition, texture conversion will be performed on a worker thread.  
  
This method attaches no [UploadHandler](Networking.UploadHandler.md) to the [UnityWebRequest](Networking.UnityWebRequest.md).  
  
UnityWebRequest.GetTexture is obsolete. Use UnityWebRequestTexture.GetTexture instead.
