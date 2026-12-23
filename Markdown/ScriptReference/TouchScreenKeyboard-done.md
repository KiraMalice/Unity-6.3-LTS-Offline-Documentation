---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TouchScreenKeyboard-done.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TouchScreenKeyboard-done.html"
source_sha256: 50888474baac4f508dc2c0cc8a504e2d22224896c972916d3dbfbf9cc8d8721f
---

**Method group is Obsolete**

# [TouchScreenKeyboard](TouchScreenKeyboard.md).done

## Declaration

```csharp
Obsolete 

public bool done;
```

### Description

Specifies if input process was finished. (Read Only)

Keyboard input process can be finished either by user tapping "Done"
button or script setting `active` property to false. Note that keyboard
might be temporarily inactive (either by sliding in/out due to
orientation change or by appearance of another keyboard), however its
input process might still be not finished and will be resumed
automatically.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Opens a keyboard and shows what has been typed.

    TouchScreenKeyboard keyboard;
    public string text = "";

    void Start()
    {
        keyboard = TouchScreenKeyboard.Open(text, TouchScreenKeyboardType.Default);
    }

    void Update()
    {
        if (keyboard != null && keyboard.status == TouchScreenKeyboard.Status.Done)
        {
            text = keyboard.text;
            print("User input is: " + text);
        }
    }
}
```
