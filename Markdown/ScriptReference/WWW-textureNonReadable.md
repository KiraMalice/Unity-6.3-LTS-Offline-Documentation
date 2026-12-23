---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WWW-textureNonReadable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WWW-textureNonReadable.html"
source_sha256: 13c50f09f7111abd7f350cb77c9b3d6119eb03ca21695a6e6a7b4a89160f9beb
---

**Method group is Obsolete**

# [WWW](WWW.md).textureNonReadable

## Declaration

```csharp
Obsolete 

public Texture2D textureNonReadable;
```

### Description

Returns a non-readable [Texture2D](Texture2D.md) generated from the downloaded data (Read Only).

Same as texture, but marks texture as non-readable, effectively freeing system memory.  
  
Additional resources: [TextureImporter.isReadable](TextureImporter-isReadable.md).

```csharp
// Get the latest webcam shot from outside "Friday's" in Times Square

using UnityEngine;
using System.Collections;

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
            renderer.material.mainTexture = www.textureNonReadable;
        }
    }
}
```
