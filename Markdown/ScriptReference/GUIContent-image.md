---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIContent-image.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIContent-image.html"
source_sha256: 7d401535009b3c5814ea46717338fa3c0f34123a73cc41e39b907ae66db2a4c6
---

# [GUIContent](GUIContent.md).image

## Declaration

```csharp
public Texture image;
```

### Description

The icon image contained.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    public Texture icon;

    void OnGUI()
    {
        if (!icon)
        {
            Debug.LogError("Add a texture on the inspector first");
            return;
        }
        GUI.Button(new Rect(0, 0, 100, 20), new GUIContent(icon));
    }
}
```
