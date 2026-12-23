---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SupportedOnRenderPipelineAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SupportedOnRenderPipelineAttribute.html"
source_sha256: 824da5004b17c52f8ffe378a3ac7c4cef9d27d0e9ebdde5ec63709101c42b48f
---

# SupportedOnRenderPipelineAttribute

class in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Set which render pipelines make a class active.

Add `[SupportedOnRenderPipeline]` above a class to set which [Render Pipeline Assets](Rendering.RenderPipelineAsset.md) make a class active. For example, `[SupportedOnRenderPipeline(typeof(HDRenderPipelineAsset))`.  
  
 `[SupportedOnRenderPipeline]` works only with some attributes - for example, [CustomEditor](CustomEditor.md).
You can use `[SupportedOnRenderPipeline]` without an argument if you want all [Scriptable Render Pipeline](../Manual/ScriptableRenderPipeline.md) Assets to make the class active.
The following example makes the `BehaviourEditor` class active when any Scriptable Render Pipeline asset is active.

```csharp
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;

[CustomEditor(typeof(Behaviour))]
[SupportedOnRenderPipeline]
public class BehaviourEditor : Editor
{
    public override void OnInspectorGUI()
    {
        EditorGUILayout.LabelField($"{nameof(BehaviourEditor)} is supported on the currently active render pipeline.");
    }
}

public class Behaviour : MonoBehaviour
{
}
```

Additional resources: [RenderPipelineAsset](Rendering.RenderPipelineAsset.md).

### Properties

| Property | Description |
| --- | --- |
| [isSupportedOnCurrentPipeline](Rendering.SupportedOnRenderPipelineAttribute-isSupportedOnCurrentPipeline.md) | The value is true if the current RenderPipelineAsset supports the attribute. |
| [renderPipelineTypes](Rendering.SupportedOnRenderPipelineAttribute-renderPipelineTypes.md) | The Render Pipeline Assets that support the attribute. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetSupportedMode](Rendering.SupportedOnRenderPipelineAttribute.GetSupportedMode.md) | Use SupportedOnRenderPipelineAttribute.GetSupportedMode to find out whether a RenderPipelineAsset supports the attribute. |

### Static Methods

| Method | Description |
| --- | --- |
| [IsTypeSupportedOnRenderPipeline](Rendering.SupportedOnRenderPipelineAttribute.IsTypeSupportedOnRenderPipeline.md) | Use this method to determine whether a type has the SupportedOnRenderPipelineAttribute attribute and determine whether a RenderPipelineAsset type supports that attribute. |
