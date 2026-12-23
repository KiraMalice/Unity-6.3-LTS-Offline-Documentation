---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Object.ToString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Object.ToString.html"
source_sha256: 9a7b7328fa03285c1c0035eb3f0c3a270cd3f72a379d2f7e4c84219773583d35
---

# [Object](Object.md).ToString

[Switch to Manual](../Manual/class-Object.md "Go to Object Component in the Manual")

## Declaration

```csharp
public string ToString();
```

### Returns

**string**
The name returned by ToString.

### Description

Returns the name of the object.

```csharp
//This script changes Text to the name of the GameObject with the script attached
//Attach this script to a GameObject
//Attach a Text GameObject in the Inspector (Create>UI>Text)

using UnityEngine;
using UnityEngine.UI;

public class Example : MonoBehaviour
{
    public Text m_Text;

    private void Start()
    {
        //Check that the Text is attached in the Inspector
        if (m_Text != null)
            //Change the Text to show the GameObject's name
            m_Text.text = "GameObject Name : " + gameObject.ToString();
    }
}
```
