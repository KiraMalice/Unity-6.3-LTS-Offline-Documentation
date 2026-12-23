---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WWW-texture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WWW-texture.html"
source_sha256: f4d5e73aca4ab92c89388c4df494a331aba0d92e0f6b96f326a9e1e8818fe633
---

**Method group is Obsolete**

# [WWW](WWW.md).texture

## Declaration

```csharp
Obsolete 

public Texture2D texture;
```

### Description

Returns a [Texture2D](Texture2D.md) generated from the downloaded data (Read Only).

The data must be an image in JPG or PNG format. If the data is not a valid
image, the generated texture will be a small image of a question mark.
It is recommended to use power-of-two size for each dimension of the image;
arbitrary sizes will also work but can load slightly slower and take up
a bit more memory. Each invocation of texture property allocates a new [Texture2D](Texture2D.md). If you
continously download textures you must use WWW.LoadImageIntoTexture or [Object.Destroy](Object.Destroy.md)
the previously created texture.  
  
For PNG files, gamma correction is applied to the texture if PNG file contains
gamma information. Display gamma for correction is assumed to be 2.0. If file
does not contain gamma information, no color correction will be performed.  
  
JPG files are loaded into [TextureFormat.RGB24](TextureFormat.RGB24.md) format, PNG files are loaded into
[TextureFormat.ARGB32](TextureFormat.ARGB32.md) format. If you want to DXT-compress the downloaded image,
use WWW.LoadImageIntoTexture instead.  
  
If the object has not finished downloading the data a dummy image will be returned.
Use isDone or [yield](YieldInstruction.md) to see if the data is available.

```csharp
using UnityEngine;
using System.Collections;

// Get the latest webcam shot from outside "Friday's" in Times Square
public class ExampleClass : MonoBehaviour
{
    public string url = "https://images.earthcam.com/ec_metros/ourcams/fridays.jpg";

    IEnumerator Start()
    {
        // Start a download of the given URL
        using (WWW www = new WWW(url))
        {
            // Wait for download to complete
            yield return www;

            // assign texture
            Renderer renderer = GetComponent<Renderer>();
            renderer.material.mainTexture = www.texture;
        }
    }
}
```

**Note:** The WWW.texture property allocates a new [Texture2D](Texture2D.md) every time it is called.
Therefore, it is important to always assign the result to a local variable so that it can
later be freed using Destroy().  
  
The call to www.texture allocates a new texture, but the texture is never deallocated because
no local reference to it exists.  
  
Alternatively, use WWW.LoadImageIntoTexture.
