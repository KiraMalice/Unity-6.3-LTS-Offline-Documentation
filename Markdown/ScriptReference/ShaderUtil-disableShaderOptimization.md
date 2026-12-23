---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil-disableShaderOptimization.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil-disableShaderOptimization.html"
source_sha256: d46d32aeea309df9407e2b3d474ba5b0f224f88da471c5defc36ce773a519a29
---

# [ShaderUtil](ShaderUtil.md).disableShaderOptimization

## Declaration

```csharp
public static bool disableShaderOptimization;
```

### Description

Disables shader optimization in the Editor.

When you set this to `true`, shader compilers don't optimize your shader code in the Editor's Scene view and Game view. This can greatly speed up the time it takes shaders to compile, but can also reduce rendering speed. The effect will depend on which shader compiler your platform uses - see [Shader compilation](../Manual/shader-compilation.md).  
  
If you restart the Editor, this setting is reset to `false`.  
  
This setting doesn't affect your built application.
