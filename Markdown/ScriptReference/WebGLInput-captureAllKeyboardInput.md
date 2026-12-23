---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebGLInput-captureAllKeyboardInput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebGLInput-captureAllKeyboardInput.html"
source_sha256: d0ca7fc3c64995fa1bce44a641cb57329b7776f242cc0fb2f8bf30248b37988e
---

# [WebGLInput](WebGLInput.md).captureAllKeyboardInput

## Declaration

```csharp
public static bool captureAllKeyboardInput;
```

### Description

Capture all keyboard inputs.

This property determines whether keyboard inputs are captured by WebGL. If this is enabled (default), all inputs will be received by the WebGL canvas regardless of focus, and other elements in the webpage will not receive keyboard inputs. You need to disable this property if you need inputs to be received by other html input elements.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
#if !UNITY_EDITOR && UNITY_WEBGL
        // disable WebGLInput.captureAllKeyboardInput so elements in web page can handle keyboard inputs
        WebGLInput.captureAllKeyboardInput = false;
#endif
    }
}
```
