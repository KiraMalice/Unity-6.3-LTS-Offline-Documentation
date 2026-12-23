---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CustomEditorForRenderPipelineAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CustomEditorForRenderPipelineAttribute-ctor.html"
source_sha256: 26f19d79103d7cff4b9f81f6478d801993a627a191202c72177e13d2da9a7b09
---

**Method group is Obsolete**

# CustomEditorForRenderPipelineAttribute Constructor

## Declaration

```csharp
Obsolete 


public CustomEditorForRenderPipelineAttribute(Type inspectedType,
Type renderPipeline);
```

## Declaration

```csharp
Obsolete 


public CustomEditorForRenderPipelineAttribute(Type inspectedType,
Type renderPipeline,
bool editorForChildClasses);
```

### Parameters

| Parameter | Description |
| --- | --- |
| inspectedType | Type that this editor can edit. |
| renderPipeline | Type of [RenderPipelineAsset](Rendering.RenderPipelineAsset.md) that that should be active for this inspector to be used. |
| editorForChildClasses | If true, child classes of inspectedType will also show this editor. Defaults to false. |

### Description

Defines which object type the custom editor class can edit.

Additional resources: [Editor](Editor.md) class.
