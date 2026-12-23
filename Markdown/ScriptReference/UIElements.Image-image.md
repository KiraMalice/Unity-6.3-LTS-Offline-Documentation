---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Image-image.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Image-image.html"
source_sha256: 8bf72e5352c1ffa4c328cee54975efdca35b57ec7d224eed80b6ab151cdd9f3f
---

# [Image](UIElements.Image.md).image

## Declaration

```csharp
public Texture image;
```

### Description

The texture to display in this image. If you assign a `Texture` or `Texture2D`, the Image element will resize and show the assigned texture.

The following example creates an `Image` element and assigns a texture to it.

```csharp
using UnityEngine;
using UnityEngine.UIElements;

public class AddImageExample : MonoBehaviour
{
    public Texture2D myTexture;    
    void OnEnable()
    {
        var root = GetComponent<UIDocument>().rootVisualElement;       
        var imageElement = new Image();
        imageElement.image = myTexture;        
        root.Add(imageElement);
    }
}
```
