---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebGLInput-mobileKeyboardSupport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebGLInput-mobileKeyboardSupport.html"
source_sha256: 1397885fdae7f8642aa25c7f437cd4783d13b3f6a70b581fcbd1254c9e367a05
---

# [WebGLInput](WebGLInput.md).mobileKeyboardSupport

## Declaration

```csharp
public static bool mobileKeyboardSupport;
```

### Description

Enable mobile keyboard support for UI input fields.

This property determines whether to enable mobile keyboard support for UI input fields. If this is enabled (default), the browser's soft keyboard will be requested when selecting an input field, and may impose some overhead to touch down and up events.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
#if !UNITY_EDITOR && UNITY_WEBGL
        // disable WebGLInput.mobileKeyboardSupport so the built-in mobile keyboard support is disabled.
        WebGLInput.mobileKeyboardSupport = false;
#endif
    }
}
```
