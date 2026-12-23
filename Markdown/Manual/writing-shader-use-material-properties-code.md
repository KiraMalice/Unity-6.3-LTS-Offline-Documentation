---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/writing-shader-use-material-properties-code.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/writing-shader-use-material-properties-code.html"
source_sha256: e2b7b6988ada24bdeb747d6a1f76d6ac669bd9c7db604053a3e9367fe78c993b
---

# Access material properties in a script

Material properties are represented in C# code by the [MaterialProperty](../ScriptReference/MaterialProperty.md) class.

To access variables defined in your HLSL code, you can call [Material.GetFloat](../ScriptReference/Material.GetFloat.md), [Material.SetFloat](../ScriptReference/Material.SetFloat.md). There are other, similar methods; see the [Material API documentation](../ScriptReference/Material.md) for a full list. When you access HLSL variables using these APIs, it doesn’t matter whether the variable is a material property or not.
