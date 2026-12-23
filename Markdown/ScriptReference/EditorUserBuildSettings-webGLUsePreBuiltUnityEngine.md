---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUserBuildSettings-webGLUsePreBuiltUnityEngine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUserBuildSettings-webGLUsePreBuiltUnityEngine.html"
source_sha256: 37cfba2adb69562550d0fb9a73cfd0b6ae2f6cc5195a26621c6afcb16ec4dfaf
---

**Removed**

# [EditorUserBuildSettings](EditorUserBuildSettings.md).webGLUsePreBuiltUnityEngine

## Declaration

```csharp
Obsolete 

public static bool webGLUsePreBuiltUnityEngine;
```

### Description

Use prebuilt JavaScript version of Unity engine.

This option is passed to the emscripten compiler for WebGL builds. If enabled, then only the user script code will be compiled to JavaScript and linked dynamically with a prebuilt Unity engine JavaScript module, which significantly reduces build iteration time. The prebuilt Unity engine module is unstripped and therefore is not suitable for release builds. For that reason this property only has effect on development builds, and is ignored otherwise.
