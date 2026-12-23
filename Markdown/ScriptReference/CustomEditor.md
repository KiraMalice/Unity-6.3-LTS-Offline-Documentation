---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CustomEditor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CustomEditor.html"
source_sha256: 6ab61dabde9535215439d765846e4f476658b9c39416aaddf0018666f746c867
---

# CustomEditor

class in
UnityEditor

## Declaration

```csharp

```

### Description

Tells an [Editor](Editor.md) class which run-time type it's an editor for.

When you make a custom editor for a component, put this attribute on the editor class.  
  
To set which `Editor` classes are active for the current Render Pipeline Asset, add a [SupportedOnRenderPipelineAttribute](Rendering.SupportedOnRenderPipelineAttribute.md) underneath the attribute.  
  
Additional resources: [Editor](Editor.md) class, [SupportedOnRenderPipelineAttribute](Rendering.SupportedOnRenderPipelineAttribute.md).

### Properties

| Property | Description |
| --- | --- |
| [isFallback](CustomEditor-isFallback.md) | If true, match this editor only if all non-fallback editors do not match. Defaults to false. |

### Constructors

| Constructor | Description |
| --- | --- |
| [CustomEditor](CustomEditor-ctor.md) | Defines which object type the custom editor class can edit. |
