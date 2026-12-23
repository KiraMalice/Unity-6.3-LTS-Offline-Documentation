---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextMesh-richText.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextMesh-richText.html"
source_sha256: e81a2ee0ff7c0bb766743d1e9bb5099380ad46389c5938dd0a29dda7a19affc7
---

# [TextMesh](TextMesh.md).richText

[Switch to Manual](../Manual/class-TextMesh.md "Go to TextMesh Component in the Manual")

## Declaration

```csharp
public bool richText;
```

### Description

Enable HTML-style tags for Text Formatting Markup.

Supported tags are:  
<color="htmlcolor">colored text</color>, where "htmlcolor" is a html color string, like "#ff0000" or "red".  
<b>bold text</b>  
<i>italic text</i>  
<size=20>sized text</size>  
<material=1>render using custom material index</material>  
<quad material=1 size=20 x=0.1 y=0.1 width=0.5 height=0.5/>, to render a single quad using the given material and UVs, used for embedding images in text.  
These are only supported for fonts set to use dynamic font rendering, except for the 'color', 'material' and 'quad' tags.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<TextMesh>().richText = true;
    }
}
```
