---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerTexture-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerTexture-ctor.html"
source_sha256: 9dc4ff76c87787f12adc3c60aa7ab3209230f2f6e014daf91359278aa80ee5be
---

# DownloadHandlerTexture Constructor

## Declaration

```csharp
public DownloadHandlerTexture();
```

### Description

Default constructor.

Convenience constructor. Assumes the value of `readable` is `false`. The [Texture](Texture.md) returned by `texture` will not have its texture data accessible from script.

```csharp
using System.Collections;
using UnityEngine;
using UnityEngine.Networking;

public class Example : MonoBehaviour
{
    IEnumerator Start()
    {
        using (var uwr = new UnityWebRequest("https://website.com/image.jpg", UnityWebRequest.kHttpVerbGET))
        {
            uwr.downloadHandler = new DownloadHandlerTexture();
            yield return uwr.SendWebRequest();
            GetComponent<Renderer>().material.mainTexture = DownloadHandlerTexture.GetContent(uwr);
        }
    }
}
```

---

## Declaration

```csharp
public DownloadHandlerTexture(bool readable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| readable | Value to set for [TextureImporter.isReadable](TextureImporter-isReadable.md). |

### Description

Constructor, allows [TextureImporter.isReadable](TextureImporter-isReadable.md) property to be set.

The value in `readable` will be used to set the [TextureImporter.isReadable](TextureImporter-isReadable.md) property when importing the downloaded texture data.

---

## Declaration

```csharp
public DownloadHandlerTexture(Networking.DownloadedTextureParams parameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| parameters | Parameters specifying various properties of texture that will be created. |

### Description

Constructor that allows you to specify the full set of supported properties when creating a texture from a downloaded image.

The value of `parameters` allows control of more properties of the texture. Refer to [Texture2D](Texture2D.md) for more information about texture properties.
