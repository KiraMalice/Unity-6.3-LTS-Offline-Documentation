---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerTexture.html"
source_sha256: eedf8a1d993b0594436705668c023f856317f28d1325764cf6762c377a485276
---

# DownloadHandlerTexture

class in
UnityEngine.Networking

/

Inherits from:[Networking.DownloadHandler](Networking.DownloadHandler.md)

/

Implemented in:[UnityEngine.UnityWebRequestTextureModule](UnityEngine.UnityWebRequestTextureModule.md)

## Declaration

```csharp

```

### Description

A [DownloadHandler](Networking.DownloadHandler.md) subclass specialized for downloading images for use as [Texture](Texture.md) objects.

`DownloadHandlerTexture` stores received data in a pre-allocated Unity [Texture](Texture.md) object. It's optimized for downloading images from web servers, and performs image decompression and decoding on a worker thread.  
  
This download handler stores received data in a buffer and on download completion decodes the data into valid Unity [Texture](Texture.md) objects. If the texture is destroyed, it can be created again by the same `DownloadHandlerTexture` object.  
  
The handler performs buffering, decompression and texture creation in native code. Additionally, decompression and texture creation are performed on a worker thread instead of the main thread, which can improve frame time when loading large textures.  
  
`DownloadHandlerTexture` only allocates managed memory when finally creating the Texture itself, which eliminates the garbage collection overhead associated with performing the byte-to-texture conversion in script.  
  
For use cases where you wish to download an image via HTTP and use it as a Texture within Unity, usage of this class is strongly recommended.

```csharp
using UnityEngine;
using UnityEngine.UI;
using UnityEngine.Networking;
using System.Collections;

[RequireComponent(typeof(Image))]
public class ImageDownloader : MonoBehaviour {
    Image _img;

    void Start () {
        _img = GetComponent<UnityEngine.UI.Image>();
        Download("https://www.mysite.com/myimage.png");
    }

    public void Download(string url) {
        StartCoroutine(LoadFromWeb(url));
    }

    IEnumerator LoadFromWeb(string url)
    {
        UnityWebRequest wr = new UnityWebRequest(url);
        DownloadHandlerTexture texDl = new DownloadHandlerTexture(true);
        wr.downloadHandler = texDl;
        yield return wr.SendWebRequest();
        if (wr.result == UnityWebRequest.Result.Success) {
            Texture2D t = texDl.texture;
            Sprite s = Sprite.Create(t, new Rect(0, 0, t.width, t.height),
                Vector2.zero, 1f);
            _img.sprite = s;
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [texture](Networking.DownloadHandlerTexture-texture.md) | Returns the downloaded Texture, or null. (Read Only) |

### Constructors

| Constructor | Description |
| --- | --- |
| [DownloadHandlerTexture](Networking.DownloadHandlerTexture-ctor.md) | Default constructor. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetContent](Networking.DownloadHandlerTexture.GetContent.md) | Returns the downloaded Texture, or null. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [data](Networking.DownloadHandler-data.md) | Returns the raw bytes downloaded from the remote server, or null. (Read Only) |
| [error](Networking.DownloadHandler-error.md) | Error message describing a failure that occurred inside the download handler. |
| [isDone](Networking.DownloadHandler-isDone.md) | Returns true if this DownloadHandler has been informed by its parent UnityWebRequest that all data has been received, and this DownloadHandler has completed any necessary post-download processing. (Read Only) |
| [nativeData](Networking.DownloadHandler-nativeData.md) | Provides direct access to downloaded data. |
| [text](Networking.DownloadHandler-text.md) | Convenience property. Returns the bytes from data interpreted as a UTF8 string. (Read Only) |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Networking.DownloadHandler.Dispose.md) | Signals that this DownloadHandler is no longer being used, and should clean up any resources it is using. |

### Protected Methods

| Method | Description |
| --- | --- |
| [CompleteContent](Networking.DownloadHandler.CompleteContent.md) | Callback, invoked when all data has been received from the remote server. |
| [GetData](Networking.DownloadHandler.GetData.md) | Callback, invoked when the data property is accessed. |
| [GetNativeData](Networking.DownloadHandler.GetNativeData.md) | Provides allocation-free access to the downloaded data as a NativeArray. |
| [GetProgress](Networking.DownloadHandler.GetProgress.md) | Callback, invoked when UnityWebRequest.downloadProgress is accessed. |
| [GetText](Networking.DownloadHandler.GetText.md) | Callback, invoked when the text property is accessed. |
| [ReceiveContentLengthHeader](Networking.DownloadHandler.ReceiveContentLengthHeader.md) | Callback, invoked with a Content-Length header is received. |
| [ReceiveData](Networking.DownloadHandler.ReceiveData.md) | Callback, invoked as data is received from the remote server. |
