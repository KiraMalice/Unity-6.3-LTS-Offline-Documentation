---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Font.HasCharacter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Font.HasCharacter.html"
source_sha256: 009842316290c3f8f99a88c21c1fdaef036240efc1fe11f8e017bd9ae7f2db6d
---

# [Font](Font.md).HasCharacter

## Declaration

```csharp
public bool HasCharacter(char c);
```

### Parameters

| Parameter | Description |
| --- | --- |
| c | The character to check for. |

### Returns

**bool**
Whether or not the font has the character specified.

### Description

Does this font have a specific character?

This function checks whether the font has a particular character defined. Some fonts do not have all characters defined (for example, no symbols, or no lower case characters).

```csharp
using UnityEngine;

public class FontCheck : MonoBehaviour
{
    // Detects if the current font of a 3D text
    // supports '-' sign
    TextMesh t;
    void Start()
    {
        t = transform.GetComponent<TextMesh>();
        if (t.font.HasCharacter('-'))
        {
            Debug.Log("Font supports '-' sign.");
        }
        else
        {
            Debug.LogWarning("This font doesnt support '-'");
        }
    }
}
```
