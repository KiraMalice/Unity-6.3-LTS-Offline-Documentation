---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineGraphicsSettingsEditorUtility.ForEachFieldOfType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineGraphicsSettingsEditorUtility.ForEachFieldOfType.html"
source_sha256: ab3a3c1cbf7af34a2c19abf6c1873982b7341321e598eb96d5d713160dca5484
---

# [RenderPipelineGraphicsSettingsEditorUtility](Rendering.RenderPipelineGraphicsSettingsEditorUtility.md).ForEachFieldOfType

## Declaration

```csharp
public static void ForEachFieldOfType(Rendering.IRenderPipelineResources resource,
Action<T> callback,
BindingFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| resource | The resources being inspected. |
| callback | The callback to appy on all matching fields. |
| flags | Binding flags to filter what kind of fields should be search. |

### Description

Iterate on each fields of the [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) of type T and perform the given callback on them.
