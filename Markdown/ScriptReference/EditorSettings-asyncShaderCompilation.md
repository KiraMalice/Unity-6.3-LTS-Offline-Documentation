---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorSettings-asyncShaderCompilation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorSettings-asyncShaderCompilation.html"
source_sha256: 81af3ff6a37a8aec30362a28d9132bae48e153b6becc8a68bb44a78e7da29896
---

# [EditorSettings](EditorSettings.md).asyncShaderCompilation

## Declaration

```csharp
public static bool asyncShaderCompilation;
```

### Description

Enable asynchronous Shader compilation in Game and Scene view.

Decouples Shader compilation from rendering to avoid Editor stalls when encountering new Shader variants. A plain cyan color dummy shader is used for rendering until the particular Shader variant compilation has finished. This option affects only Game and Scene view in the Editor.
