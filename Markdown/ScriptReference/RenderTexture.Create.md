---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture.Create.html"
source_sha256: 621050c918c0a8fda1fd29b62ea177b5791de8b27ff9293663e19730d5a9a5ef
---

# [RenderTexture](RenderTexture.md).Create

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public bool Create();
```

### Returns

**bool**
True if the texture is created, else false.

### Description

Actually creates the RenderTexture.

RenderTexture constructor does not actually create the hardware texture;
by default the texture is created the first time it is set [active](RenderTexture-active.md).
Calling `Create` lets you create it up front. `Create` does nothing
if the texture is already created.  
  
The initial contents of a newly created render texture are undefined. On some platforms and APIs the contents will default to black, but you shouldn't depend on this. You can use [LoadStoreActionDebugModeSettings](Rendering.LoadStoreActionDebugModeSettings.md) to highlight undefined areas of the display, to help you debug rendering problems on mobile platforms.  
  
Additional resources: [Release](RenderTexture.Release.md), [IsCreated](RenderTexture.IsCreated.md) functions.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    public RenderTexture rt;

    void  Start()
    {
        rt = new RenderTexture(256, 256, 16, RenderTextureFormat.ARGB32);
        rt.Create();

        // Add code here to work on the render texture

        // Release the hardware resources used by the render texture
        rt.Release();
    }
}
```
