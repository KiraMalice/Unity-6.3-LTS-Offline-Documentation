---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebGLInput-stickyCursorLock.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebGLInput-stickyCursorLock.html"
source_sha256: be1cf7f429bd67bf319a0b399b7146072d55bbb8147b627ed38162cbb5813a59
---

# [WebGLInput](WebGLInput.md).stickyCursorLock

## Declaration

```csharp
public static bool stickyCursorLock;
```

### Description

Set cursor lock behavior to be "sticky" or "unsticky".

Sticky cursor lock means if the browser unlocks the cursor when the user presses the ESC key, the cursor will remain locked in Unity. To match the browser's behavior, this property can be set to false, which will "unstick" the cursor lock and unlock it in Unity as well. The default value for this propery is true.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
#if !UNITY_EDITOR && UNITY_WEBGL
        // disable WebGLInput.stickyCursorLock so if the browser unlocks the cursor (with the ESC key) the cursor will unlock in Unity
        WebGLInput.stickyCursorLock = false;
#endif
    }
}
```
