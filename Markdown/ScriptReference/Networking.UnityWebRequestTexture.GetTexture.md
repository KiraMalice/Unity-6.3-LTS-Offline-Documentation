---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequestTexture.GetTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequestTexture.GetTexture.html"
source_sha256: 5e5ec1f4245889139b215e38444ebfdb16513ac27d3dc3439291414ba6be2c15
---

# [UnityWebRequestTexture](Networking.UnityWebRequestTexture.md).GetTexture

## Declaration

```csharp
public static Networking.UnityWebRequest GetTexture(string uri);
```

## Declaration

```csharp
public static Networking.UnityWebRequest GetTexture(Uri uri);
```

## Declaration

```csharp
public static Networking.UnityWebRequest GetTexture(string uri,
bool nonReadable);
```

## Declaration

```csharp
public static Networking.UnityWebRequest GetTexture(Uri uri,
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

Create a [UnityWebRequest](Networking.UnityWebRequest.md) intended to download an image via HTTP GET and create a [Texture](Texture.md) based on the retrieved data.

Use `UnityWebRequestTexture.GetTexture` to retrieve a Texture file from a remote server. This function is very similar to `UnityWebRequest.Get`, but is optimized for downloading and storing textures efficiently. It creates a [UnityWebRequest](Networking.UnityWebRequest.md) and sets the target URL to the one specified as a string or uri object in the `uri` argument. No other flags or custom headers are set.  
  
This method attaches a [DownloadHandlerTexture](Networking.DownloadHandlerTexture.md) object to the [UnityWebRequest](Networking.UnityWebRequest.md). [DownloadHandlerTexture](Networking.DownloadHandlerTexture.md) is a specialized [DownloadHandler](Networking.DownloadHandler.md) optimized for storing images that are to be used as textures in the Unity Engine. Using this class significantly reduces memory reallocation compared to downloading raw bytes and creating a texture manually in script. In addition, texture conversion is performed on a worker thread.  
  
This method attaches no [UploadHandler](Networking.UploadHandler.md) to the [UnityWebRequest](Networking.UnityWebRequest.md).  
  
The texture is created as if it stores color data. Only JPG and PNG formats are supported.  
  
Additional resources: [TextureImporter.sRGBTexture](TextureImporter-sRGBTexture.md).

```csharp
using UnityEngine;
using UnityEngine.Networking;
using System.Collections;

public class MyBehaviour : MonoBehaviour
{
    void Start()
    {
        StartCoroutine(GetText());
    }

    IEnumerator GetText()
    {
        using (UnityWebRequest uwr = UnityWebRequestTexture.GetTexture("https://www.my-server.com/myimage.png"))
        {
            yield return uwr.SendWebRequest();

            if (uwr.result != UnityWebRequest.Result.Success)
            {
                Debug.Log(uwr.error);
            }
            else
            {
                // Get downloaded asset bundle
                var texture = DownloadHandlerTexture.GetContent(uwr);
            }
        }
    }
}
```

---

## Declaration

```csharp
public static Networking.UnityWebRequest GetTexture(string uri,
Networking.DownloadedTextureParams parameters);
```

## Declaration

```csharp
public static Networking.UnityWebRequest GetTexture(Uri uri,
Networking.DownloadedTextureParams parameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| uri | The URI of the image to download. |
| parameters | Parameters specifying various properties of texture that will be created. |

### Returns

**UnityWebRequest**
A [UnityWebRequest](Networking.UnityWebRequest.md) properly configured to download an image and convert it to a [Texture](Texture.md).

### Description

Create a [UnityWebRequest](Networking.UnityWebRequest.md) intended to download an image via HTTP GET and create a [Texture](Texture.md) based on the retrieved data.

Same as an overload with only `uri` parameter, except that it allows more control over the properties of texture that will be created. For example, using this overload you can disable creation of mipmaps or use linear color space.

```csharp
using System.Collections;
using UnityEngine;
using UnityEngine.Networking;

public class NewMonoBehaviourScript : MonoBehaviour
{
   void Start()
   {
       StartCoroutine(GetText());
   }

    IEnumerator GetText()
    {
        // Use linear color space and reduce memory usage by disabling mipmaps and ability to read pixels
        var parameters = DownloadedTextureParams.Default;
        parameters.readable = false;
        parameters.mipmapChain = false;
        parameters.linearColorSpace = true;
        using (UnityWebRequest uwr = UnityWebRequestTexture.GetTexture("https://www.my-server.com/myimage.png", parameters))
        {
            yield return uwr.SendWebRequest();

            if (uwr.result != UnityWebRequest.Result.Success)
            {
                Debug.Log(uwr.error);
            }
            else
            {
                // Get downloaded asset bundle
                var texture = DownloadHandlerTexture.GetContent(uwr);
            }
        }
    } 
}
```
