---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CustomEditorForRenderPipelineAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CustomEditorForRenderPipelineAttribute.html"
source_sha256: d4867a671a88ed78198403c75e0ef728b6416af53a3fda9c9f8baa89556d1c32
---

**Method group is Obsolete**

# CustomEditorForRenderPipelineAttribute

class in
UnityEditor

/

Inherits from:[CustomEditor](CustomEditor.md)

## Declaration

```csharp
Obsolete
```

### Description

Tells an Editor class which run-time type it's an editor for when the given RenderPipeline is activated.

When you make a custom editor for a component that changes based on the active RenderPipeline you need to put this attribute on the class.  
  
Additional resources: [Editor](Editor.md) class.

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [isFallback](CustomEditor-isFallback.md) | If true, match this editor only if all non-fallback editors do not match. Defaults to false. |
