---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.GetInteger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.GetInteger.html"
source_sha256: 97ef37a17d58795b37666398609f17dd13d2bf9528a871bfe0c328b38c754b91
---

# [Material](Material.md).GetInteger

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public int GetInteger(string name);
```

## Declaration

```csharp
public int GetInteger(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Returns

**int**
The integer property value. Returns `0` if the integer property is not found.

### Description

Get a named integer value. If the integer property is not found an exception is thrown.

Additional resources: [SetInteger](Material.SetInteger.md), [Materials](../Manual/Materials.md), [ShaderLab documentation](../Manual/Shaders.md), [Shader.PropertyToID](Shader.PropertyToID.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Renderer rend = GetComponent<Renderer> ();
        rend.material.shader = Shader.Find("MyFlipBook");
        print(rend.material.GetInteger("_NumFrames"));
    }
}
```
