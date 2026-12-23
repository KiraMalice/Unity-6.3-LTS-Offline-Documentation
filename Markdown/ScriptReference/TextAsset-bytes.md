---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextAsset-bytes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextAsset-bytes.html"
source_sha256: 874dc8fc58840aa2fd0f0ef96961fd6724b7c39b03c58e354e031d8fee251799
---

# [TextAsset](TextAsset.md).bytes

[Switch to Manual](../Manual/class-TextAsset.md "Go to TextAsset Component in the Manual")

## Declaration

```csharp
public byte[] bytes;
```

### Description

The raw bytes of the text asset. (Read Only)

This returns an array containing all the data in a file, including invisible
characters such as byte-order marks for Unicode text files.  
  
This property returns a new C# array with a copy of the asset data every time it's called. To get access
the original asset data without creating an additional copy, use [GetData](TextAsset.GetData.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Drag a .jpg or .png file onto the image variable.
    TextAsset image;

    void Start()
    {
        var tex = new Texture2D(4, 4);
        tex.LoadImage(image.bytes);
        GetComponent<Renderer>().material.mainTexture = tex;
    }
}
```

Additional resources: [text](TextAsset-text.md), [GetData](TextAsset.GetData.md), [Text Assets](../Manual/class-TextAsset.md).
