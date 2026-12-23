---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingWindowEnvironmentSection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingWindowEnvironmentSection.html"
source_sha256: da261174bd146b0a00e39688c80246d527840577fe199305d36dee4c0358a5a9
---

# LightingWindowEnvironmentSection

class in
UnityEditor

## Declaration

```csharp

```

### Description

Base class for the Inspector that overrides the Environment section of the Lighting window.

See also [SupportedOnRenderPipelineAttribute](Rendering.SupportedOnRenderPipelineAttribute.md).

```csharp
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;

[SupportedOnRenderPipeline(typeof(CustomSRPAsset))]
class CustomEnvironmentSection : LightingWindowEnvironmentSection
{
    public override void OnInspectorGUI()
    {
        // The following will be displayed instead of the Environment section in the LightingWindow
        EditorGUILayout.LabelField("My Custom Environment Section !!");
    }
}


//Below is a custom empty render pipeline only here for explaining the filtering in ScriptableRenderPipelineExtension

class CustomSRP : RenderPipeline
{
    protected override void Render(ScriptableRenderContext context, Camera[] cameras)
    { /* My custom rendering algorithm */ }
}

class CustomSRPAsset : RenderPipelineAsset
{
    protected override RenderPipeline CreatePipeline()
    {
        return new CustomSRP();
    }
}
```

In this example, the Environment section of the Lighting window is overridden when the CustomSRP is in use.

### Public Methods

| Method | Description |
| --- | --- |
| [OnDisable](LightingWindowEnvironmentSection.OnDisable.md) | OnDisable is called when this Inspector override is not used anymore. |
| [OnEnable](LightingWindowEnvironmentSection.OnEnable.md) | OnEnable is called when this Inspector override is used. |
| [OnInspectorGUI](LightingWindowEnvironmentSection.OnInspectorGUI.md) | A callback that is called when drawing the Environment section in the Lighting window. |
