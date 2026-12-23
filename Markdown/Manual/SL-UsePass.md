---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/SL-UsePass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/SL-UsePass.html"
source_sha256: 6760f4b75f473a7f18f40fa09e44cab1a4936c9a80c6c70c7cb2fbbbfbbed3c4
---

# UsePass directive in ShaderLab reference

For information on adding a name to a Pass in ShaderLab code, see [ShaderLab: adding a name to a Pass](SL-Name.md).

## Render pipeline compatibility

| **Feature name** | **Universal Render Pipeline (URP)** | **High Definition Render Pipeline (HDRP)** | **Custom SRP** | **Built-in Render Pipeline** |
| --- | --- | --- | --- | --- |
| **UsePass** | Yes | Yes | Yes | Yes |

## Syntax

| **Signature** | **Function** |
| --- | --- |
| `UsePass "Shader object name/PASS NAME IN UPPERCASE"` | Inserts the named Pass from the named Shader object.  If the named Shader object contains more than one SubShader, Unity iterates over the SubShaders until it finds the first supported SubShader that contains a Pass with the given name. For information on how Unity determines whether a SubShader is supported, see [Shader objects introduction](shader-objects.md).  If the SubShader contains more than one Pass with the same name, Unity returns the last Pass it finds.  If Unity does not find a matching Pass, it shows the [error shader](shader-error.md). |

## Additional resources

- [Include a shader pass with the UsePass command](writing-shader-usepass.md)
