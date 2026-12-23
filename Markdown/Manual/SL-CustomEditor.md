---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/SL-CustomEditor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/SL-CustomEditor.html"
source_sha256: f43e7774f7b6eba37f58c59fa8ce0cddb432c5aab69b82c6ebd1041c1ed42b62
---

# Custom Editor block in ShaderLab reference

This page contains information on using a `CustomEditor` or `CustomEditorForRenderPipeline` block in your ShaderLab code to assign [custom editors](editor-CustomEditors.md).

## Render pipeline compatibility

| **Feature name** | **Universal Render Pipeline (URP)** | **High Definition Render Pipeline (HDRP)** | **Custom SRP** | **Built-in Render Pipeline** |
| --- | --- | --- | --- | --- |
| **ShaderLab: CustomEditor block** | Yes | Yes | Yes | Yes |
| **ShaderLab: CustomEditorForRenderPipeline block** | Yes | Yes | Yes | No |

## Syntax

| **Signature** | **Function** |
| --- | --- |
| `CustomEditor "[custom editor class name]"` | Unity uses the custom editor defined in the named class, unless this is overridden by a `CustomEditorForRenderPipeline` block. |
| `CustomEditorForRenderPipeline "[custom editor class name]" "[render pipeline asset class name]"` | When the active render pipeline asset is the named type, Unity uses the custom editor defined in the named class. |

## Additional resources

- [Adding material properties to shaders](writing-shader-change-properties.md)
