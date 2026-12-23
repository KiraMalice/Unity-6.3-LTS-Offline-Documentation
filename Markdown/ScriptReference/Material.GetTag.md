---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.GetTag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.GetTag.html"
source_sha256: 488aa9e3280677c68055a34922052c85e1cff04863303d1d06a87e8a7546d508
---

# [Material](Material.md).GetTag

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public string GetTag(string tag,
bool searchFallbacks);
```

## Declaration

```csharp
public string GetTag(string tag,
bool searchFallbacks,
string defaultValue);
```

### Description

Get the value of material's shader tag.

If the material's shader does not define the tag, `defaultValue` is returned.  
  
If `searchFallbacks` is `true` then this function will look for tag in all subshaders
and all fallbacks. If `searchFallbacks` is `false` then only the currently used subshader
will be queried for the tag.  
  
Using `GetTag` without searching through fallbacks makes it possible to detect which
subshader is currently being used: add a custom tag to each subshader with different value,
and query the value at run time. For example, Unity water uses this function to
detect when the shader falls back to non-reflective one, and turns off reflection camera
in that case.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Attach this to a gameObject that has a renderer.

    string materialTag = "RenderType";

    void Start()
    {
        Renderer rend = GetComponent<Renderer>();
        string result = rend.material.GetTag(materialTag, true, "Nothing");

        if (result == "Nothing")
        {
            Debug.LogError(materialTag + " not found in " + rend.material.shader.name);
        }
        else
        {
            Debug.Log("Tag found!, its value: " + result);
        }
    }
}
```
