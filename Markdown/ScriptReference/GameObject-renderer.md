---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject-renderer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject-renderer.html"
source_sha256: 1c9c1e7fd2680e66169e3d0ebafee79150465b9f05a7811c39fcff30f9d068ed
---

**Removed**

# [GameObject](GameObject.md).renderer

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
Obsolete 

public Component renderer;
```

### Description

The [Renderer](Renderer.md) attached to this GameObject (Read Only). (Null if there is none attached).

GameObject.renderer is obsolete. Instead you should use GetComponent<Renderer>() to access the Renderer component of a GameObject.  
  
Access the Renderer component of a GameObject to read or manipulate the GameObject’s Material, visibility, shadow reception and perform various other useful effects to the GameObject’s appearance.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Renderer m_ObjectRenderer;

    void Start()
    {
        //Fetch the GameObject's Renderer component
        m_ObjectRenderer = GetComponent<Renderer>();
        //Change the GameObject's Material Color to red
        m_ObjectRenderer.material.color = Color.red;
    }
}
```
